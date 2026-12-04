
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from backend.app.models import Incident


def get_all_incidents(
    db: Session,
    severity: str = None,
    incident_status: str = None,
    skip: int = 0,
    limit: int = 100
):
    query = db.query(Incident)

    if severity:
        query = query.filter(Incident.severity == severity)

    if incident_status:
        query = query.filter(Incident.status == incident_status)

    return (
        query
        .order_by(Incident.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_incident_by_id(db: Session, incident_id: int):
    incident = db.query(Incident).filter(
        Incident.id == incident_id
    ).first()

    if not incident:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incident not found"
        )

    return incident


def update_incident_status(
    db: Session,
    incident_id: int,
    new_status: str
):
    incident = get_incident_by_id(db, incident_id)

    incident.status = new_status

    db.commit()
    db.refresh(incident)

    return incident
