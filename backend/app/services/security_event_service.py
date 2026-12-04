
from sqlalchemy.orm import Session

from backend.app.models import SecurityEvent
from backend.app.schemas.security_event import SecurityEventCreate


def create_security_event(
    db: Session,
    event_data: SecurityEventCreate
):
    new_event = SecurityEvent(
        username=event_data.username,
        event_type=event_data.event_type,
        source_ip=event_data.source_ip,
        status=event_data.status,
        description=event_data.description
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


def get_all_security_events(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(SecurityEvent)
        .order_by(SecurityEvent.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
