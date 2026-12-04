
from datetime import datetime, timedelta
import ipaddress

from sqlalchemy.orm import Session

from backend.app.models import SecurityEvent


EVENT_MAPPING = {
    "Successful Login": 1,
    "Failed Login": 2,
    "Privilege Escalation": 3
}

STATUS_MAPPING = {
    "Success": 1,
    "Failed": 2,
    "Suspicious": 3
}


def extract_ml_features(
    db: Session,
    username: str | None,
    event_type: str,
    source_ip: str | None,
    status: str,
    exclude_event_id: int | None = None
):
    """
    Convert a security event into the exact numerical
    features expected by the trained Isolation Forest model.
    """

    # Validate event and status mappings.
    if event_type not in EVENT_MAPPING:
        raise ValueError(
            f"Unsupported event type for ML: {event_type}"
        )

    if status not in STATUS_MAPPING:
        raise ValueError(
            f"Unsupported status for ML: {status}"
        )

    # Calculate whether the source IP is private.
    if source_ip:
        try:
            ip = ipaddress.ip_address(source_ip)

            # Match the IPv4 private ranges used during training.
            if ip.version == 4:
                first, second, *_ = map(int, source_ip.split("."))

                ip_is_private = int(
                    first == 10
                    or (first == 172 and 16 <= second <= 31)
                    or (first == 192 and second == 168)
                )
            else:
                ip_is_private = 0

        except ValueError:
            raise ValueError("Invalid source IP address.")
    else:
        ip_is_private = 0

    # Count previous failed logins within the last 10 minutes.
    failed_login_count = 0

    if username and source_ip:
        cutoff_time = datetime.now() - timedelta(minutes=10)

        failed_login_count = (
            db.query(SecurityEvent)
            .filter(
                SecurityEvent.username == username,
                SecurityEvent.source_ip == source_ip,
                SecurityEvent.event_type == "Failed Login",
                SecurityEvent.created_at >= cutoff_time,
                SecurityEvent.id != exclude_event_id
            )
            .count()
        )

    return {
        "event_type": EVENT_MAPPING[event_type],
        "status": STATUS_MAPPING[status],
        "ip_is_private": ip_is_private,
        "failed_login_count_10m": failed_login_count
    }
