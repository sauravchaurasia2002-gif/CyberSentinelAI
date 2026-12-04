
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models import User
from backend.app.schemas.security_event import (
    SecurityEventCreate,
    SecurityEventResponse,
    SecurityEventAnalysisResponse
)

from backend.app.services.security_event_service import (
    create_security_event,
    get_all_security_events
)

from backend.app.services.ml_feature_service import (
    extract_ml_features
)

from backend.app.services.ml_detection_service import (
    predict_security_event
)

from backend.app.services.incident_service import (
    save_detected_threats
)

from backend.app.services.rule_detection_service import (
    detect_rules_for_event
)

from backend.app.security.dependencies import (
    get_current_user,
    require_role
)


router = APIRouter(
    prefix="/security-events",
    tags=["Security Events"]
)


@router.post(
    "/",
    response_model=SecurityEventAnalysisResponse,
    status_code=status.HTTP_201_CREATED
)
def add_security_event(
    event_data: SecurityEventCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("Admin", "Security Analyst")
    )
):

    # Step 1: Save the original security event.
    new_event = create_security_event(db, event_data)

    ml_analysis = {
        "success": False,
        "message": "ML analysis not completed."
    }

    incident_created = False
    incident_id = None

    # Run rule-based threat detection.
    rule_analysis = {
        "success": False,
        "message": "Rule-based analysis not completed.",
        "threats_detected": []
    }

    try:
        rule_threats = detect_rules_for_event(
            db=db,
            event_id=new_event.id
        )

        # Save detected rule-based threats as incidents.
        incident_result = save_detected_threats(
            db,
            rule_threats
        )

        # Update the overall incident summary.
        if incident_result["created_incidents"]:
            incident_created = True

            if incident_id is None:
                incident_id = (
                    incident_result["created_incidents"][0].id
                )

        elif (
            incident_result["skipped_incident_ids"]
            and incident_id is None
        ):
            incident_id = (
                incident_result["skipped_incident_ids"][0]
            )

        rule_analysis = {
            "success": True,
            "message": "Rule-based analysis completed.",
            "threats_detected": rule_threats,
            "threat_count": len(rule_threats),
            "incidents_created": incident_result["created_count"],
            "incidents_skipped": incident_result["skipped_count"],
            "incident_ids": [
                incident.id
                for incident in incident_result["created_incidents"]
            ],
            "skipped_incident_ids": incident_result[
                "skipped_incident_ids"
            ]
        }

    except Exception as error:
        rule_analysis = {
            "success": False,
            "message": str(error),
            "threats_detected": []
        }

    # Step 2: Extract numerical ML features.
    try:
        features = extract_ml_features(
            db=db,
            username=new_event.username,
            event_type=new_event.event_type,
            source_ip=new_event.source_ip,
            status=new_event.status,
            exclude_event_id=new_event.id
        )

        # Step 3: Request prediction from Ubuntu ML API.
        prediction_result = predict_security_event(features)

        ml_analysis = prediction_result

        # Step 4: Create an incident if an anomaly is detected.
        security_analysis = prediction_result.get(
            "security_analysis", {}
        )

        if security_analysis.get("is_anomaly") is True:

            anomaly_score = security_analysis.get(
                "anomaly_score"
            )

            threshold = security_analysis.get("threshold")

            threat = {
                "threat_type": "ML Anomaly",
                "username": new_event.username,
                "source_ip": new_event.source_ip,
                "severity": "MEDIUM",
                "description": (
                    f"ML model detected a potential anomaly. "
                    f"Event type: {new_event.event_type}. "
                    f"Status: {new_event.status}. "
                    f"Anomaly score: {anomaly_score}. "
                    f"Threshold: {threshold}."
                )
            }

            incident_result = save_detected_threats(
                db,
                [threat]
            )

            if incident_result["created_incidents"]:
                incident_created = True
                incident_id = (
                    incident_result["created_incidents"][0].id
                )

            elif incident_result["skipped_incident_ids"]:
                incident_id = (
                    incident_result["skipped_incident_ids"][0]
                )

    except ValueError as error:
        ml_analysis = {
            "success": False,
            "message": str(error)
        }

    except RuntimeError as error:
        ml_analysis = {
            "success": False,
            "message": str(error)
        }

    # Step 5: Return the saved event and ML analysis.
    return SecurityEventAnalysisResponse(
        id=new_event.id,
        username=new_event.username,
        event_type=new_event.event_type,
        source_ip=new_event.source_ip,
        status=new_event.status,
        description=new_event.description,
        ml_analysis=ml_analysis,
        rule_analysis=rule_analysis,
        incident_created=incident_created,
        incident_id=incident_id
    )


@router.get(
    "/",
    response_model=list[SecurityEventResponse]
)
def list_security_events(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_security_events(db, skip, limit)
