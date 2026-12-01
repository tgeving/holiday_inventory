from typing import Literal
from fastapi import APIRouter, Query
from backend.app.services import locations_service

router = APIRouter(prefix="/locations", tags=["Locations"])

@router.get("/")
def read_all_locations(
    search: str | None = Query(default=None, description="Search by exact location name"),
    sort_by: Literal["created_at", "location_name"] = Query(
        default="created_at", description="Column to sort by"
    ),
    order: Literal["asc", "desc"] = Query(
        default="asc", description="Sort direction"
    ),
    limit: int = Query(default=0, ge=1, le=100, description="Max items to return"),
    offset: int = Query(default=0, ge=0, description="Number of items to skip"),
):
    """Fetch all holiday inventory location name with optional filtering, sorting, and pagination.
    Args:
        search: Exact location name to match.
        sort_by: Column name to sort results by (e.g., "created_at", "location_name").
        order: Sort direction, either "asc" or "desc".
        limit: Maximum number of items to return per page.
        offset: Number of items to skip before returning results.
    """
    return locations_service.get_all_locations(
        search=search,
        sort_by=sort_by,
        order=order,
        limit=limit,
        offset=offset,
    )

@router.get_by_id("/{location_id}")
def read_location_by_id(
    location_id: int
):
    """Fetch a specific holiday inventory location by its ID.
    Args:
        location_id: The ID of the location to fetch.
    """
    return locations_service.get_location_by_id(location_id=location_id)

@router.post_location("/")
def create_location(
    location_name: str = Query(..., description="The name of the location to create")
):
    """Create a new holiday inventory location.
    Args:
        location_name: The name of the location to create.
    """
    return locations_service.post_location(location_name=location_name)

@router.patch_location("/{location_id}")
def update_location(
    location_id: int,
    location_name: str = Query(..., description="The new name for the location")
):
    """Update an existing holiday inventory location's name.
    Args:
        location_id: The ID of the location to update.
        location_name: The new name for the location.
    """
    return locations_service.update_location(location_id=location_id, location_name=location_name)

@router.delete_location("/{location_id}")
def delete_location(
    location_id: int
):
    """Delete a specific holiday inventory location by its ID.
    Args:
        location_id: The ID of the location to delete.
    """
    return locations_service.delete_location(location_id=location_id)
