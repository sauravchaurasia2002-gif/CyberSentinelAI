
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models import User
from backend.app.schemas.incident import (
    IncidentResponse,
    IncidentStatusUpdate
)
from backend.app.services.incident_management_service import (
    get_all_incidents,
    get_incident_by_id,
    update_incident_status
)
from backend.app.security.dependencies import (
    get_current_user,
    require_role
)

router = APIRouter(
    prefix="/incidents",
    tags=["Incident Management"]
)


@router.get("/", response_model=list[IncidentResponse])
def list_incidents(
    severity: Optional[str] = Query(default=None),
    incident_status: Optional[str] = Query(default=None),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_incidents(
        db,
        severity,
        incident_status,
        skip,
        limit
    )


@router.get("/{incident_id}", response_model=IncidentResponse)
def incident_details(
    incident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_incident_by_id(db, incident_id)


@router.patch("/{incident_id}/status", response_model=IncidentResponse)
def change_incident_status(
    incident_id: int,
    status_data: IncidentStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("Admin", "Security Analyst")
    )
):
    return update_incident_status(
        db,
        incident_id,
        status_data.status
    )
