
from sqlalchemy.orm import Session

from backend.app.models import Incident


def save_detected_threats(db: Session, threats: list):
    """
    Save detected threats as incidents in MySQL.

    Avoid creating another open incident for the same
    threat category, username and source IP.
    """

    created_incidents = []
    skipped_incidents = []

    try:
        for threat in threats:

            threat_category = threat["threat_type"]
            username = threat.get("username")
            source_ip = threat.get("source_ip")

            # Check whether an equivalent open incident exists
            existing_incident = db.query(Incident).filter(
                Incident.threat_category == threat_category,
                Incident.affected_username == username,
                Incident.source_ip == source_ip,
                Incident.status.in_(["New", "Investigating"])
            ).first()

            if existing_incident:
                skipped_incidents.append(existing_incident.id)
                continue

            new_incident = Incident(
                title=threat_category,
                description=threat["description"],
                threat_category=threat_category,
                affected_username=username,
                source_ip=source_ip,
                severity=threat["severity"],
                status="New"
            )

            db.add(new_incident)
            created_incidents.append(new_incident)

        db.commit()

        for incident in created_incidents:
            db.refresh(incident)

        return {
            "created_count": len(created_incidents),
            "skipped_count": len(skipped_incidents),
            "created_incidents": created_incidents,
            "skipped_incident_ids": skipped_incidents
        }

    except Exception:
        db.rollback()
        raise
