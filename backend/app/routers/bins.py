from typing import Literal
from fastapi import APIRouter, Query
from backend.app.services import bins_service

router = APIRouter(prefix="/bins", tags=["Bins"])

@router.get("/")
def read_all_bins(
    search: int | None = Query(default=None, description="Search by exact bin number"),
    sort_by: Literal["created_at", "bin_no"] = Query(
        default="created_at", description="Column to sort by"
    ),
    order: Literal["asc", "desc"] = Query(
        default="asc", description="Sort direction"
    ),
    limit: int = Query(default=0, ge=1, le=100, description="Max items to return"),
    offset: int = Query(default=0, ge=0, description="Number of items to skip"),
):
    """Fetch all holiday inventory bins with optional filtering, sorting, and pagination.
    Args:
        search: Exact bin number to match.
        sort_by: Column name to sort results by (e.g., "created_at", "bin_no").
        order: Sort direction, either "asc" or "desc".
        limit: Maximum number of items to return per page.
        offset: Number of items to skip before returning results.
    """
    return bins_service.get_all_bins(
        search=search,
        sort_by=sort_by,
        order=order,
        limit=limit,
        offset=offset,
    )

@router.get_by_id("/{bin_id}")
def read_bin_by_id(
    bin_id: int
):
    """Fetch a specific holiday inventory bin by its ID.
    Args:
        bin_id: The ID of the bin to fetch.
    """
    return bins_service.get_bin_by_id(bin_id=bin_id)

@router.post_bin("/")
def create_bin(
    bin_name: str = Query(..., description="The name of the bin to create")
):
    """Create a new holiday inventory bin.
    Args:
        bin_name: The name of the bin to create.
    """
    return bins_service.post_bin(bin_name=bin_name)

@router.patch_bin("/{bin_id}")
def update_bin(
    bin_id: int,
    bin_name: str = Query(..., description="The new name for the bin")
):
    """Update an existing holiday inventory bin's name.
    Args:
        bin_id: The ID of the bin to update.
        bin_name: The new name for the bin.
    """
    return bins_service.update_bin(bin_id=bin_id, bin_name=bin_name)   

@router.delete_bin("/{bin_id}")
def delete_bin(
    bin_id: int
):
    """Delete a specific holiday inventory bin by its ID.
    Args:
        bin_id: The ID of the bin to delete.
    """
    return bins_service.delete_bin(bin_id=bin_id)
