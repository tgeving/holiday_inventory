from typing import Literal
from fastapi import APIRouter, Query
from backend.app.services import bins_service, categories_service

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("/")
def read_all_categories(
    search: str | None = Query(default=None, description="Search by category name"),
    sort_by: Literal["created_at", "category_name"] = Query(
        default="created_at", description="Column to sort by"
    ),
    order: Literal["asc", "desc"] = Query(
        default="asc", description="Sort direction"
    ),
    limit: int = Query(default=0, ge=1, le=100, description="Max items to return"),
    offset: int = Query(default=0, ge=0, description="Number of items to skip"),
):
    """Fetch all holiday inventory categories with optional filtering, sorting, and pagination.
    Args:
        search: Partial keyword to match across category name.
        sort_by: Column name to sort results by (e.g., "created_at", "category_name").
        order: Sort direction, either "asc" or "desc".
        limit: Maximum number of items to return per page.
        offset: Number of items to skip before returning results.
    """
    return categories_service.get_all_categories(
        search=search,
        sort_by=sort_by,
        order=order,
        limit=limit,
        offset=offset,
    )

@router.get_by_id("/{category_id}")
def read_category_by_id(
    category_id: int
):
    """Fetch a specific holiday inventory category by its ID.
    Args:
        category_id: The ID of the category to fetch.
    """
    return categories_service.get_category_by_id(category_id=category_id)

@router.post_category("/")
def create_category(
    category_name: str = Query(..., description="The name of the category to create")
):
    """Create a new holiday inventory category.
    Args:
        category_name: The name of the category to create.
    """
    return categories_service.post_category(category_name=category_name)

@router.patch_category("/{category_id}")
def update_category(
    category_id: int,
    category_name: str = Query(..., description="The new name for the category")
):
    """Update an existing holiday inventory category's name.
    Args:
        category_id: The ID of the category to update.
        category_name: The new name for the category.
    """
    return categories_service.update_category(category_id=category_id, category_name=category_name)

@router.delete_category("/{category_id}")
def delete_category(
    category_id: int
):
    """Delete a specific holiday inventory category by its ID.
    Args:
        category_id: The ID of the category to delete.
    """
    return categories_service.delete_category(category_id=category_id)
