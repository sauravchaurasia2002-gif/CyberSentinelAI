
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from backend.app.models import SecurityEvent


def detect_rules_for_event(
    db: Session,
    event_id: int
):
    """
    Apply rule-based detection to a newly saved security event.
    """

    event = (
        db.query(SecurityEvent)
        .filter(SecurityEvent.id == event_id)
        .first()
    )

    if event is None:
        raise ValueError("Security event not found.")

    threats = []

    # Rule 1: Brute-force detection.
    # Count failed logins from the same username and IP
    # during the previous 10 minutes, including this event.
    if (
        event.event_type.lower() == "failed login"
        and event.username
        and event.source_ip
    ):
        cutoff_time = datetime.now() - timedelta(minutes=10)

        failed_count = (
            db.query(SecurityEvent)
            .filter(
                SecurityEvent.username == event.username,
                SecurityEvent.source_ip == event.source_ip,
                SecurityEvent.event_type == "Failed Login",
                SecurityEvent.status == "Failed",
                SecurityEvent.created_at >= cutoff_time
            )
            .count()
        )

        if failed_count >= 3:
            threats.append({
                "threat_type": "Brute Force Attack",
                "username": event.username,
                "source_ip": event.source_ip,
                "severity": "HIGH",
                "description": (
                    f"{failed_count} failed login attempts "
                    f"detected within 10 minutes for "
                    f"{event.username} from {event.source_ip}."
                )
            })

    # Rule 2: Privilege escalation detection.
    if event.event_type.lower() == "privilege escalation":
        threats.append({
            "threat_type": "Privilege Escalation",
            "username": event.username,
            "source_ip": event.source_ip,
            "severity": "CRITICAL",
            "description": (
                event.description
                or "Privilege escalation activity detected."
            )
        })

    # Rule 3: Suspicious login detection.
    if event.event_type.lower() == "suspicious login":
        threats.append({
            "threat_type": "Suspicious Login",
            "username": event.username,
            "source_ip": event.source_ip,
            "severity": "MEDIUM",
            "description": (
                event.description
                or "Suspicious login activity detected."
            )
        })

    return threats
