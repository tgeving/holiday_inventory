from backend.app.database import get_db_connection

ALLOWED_SORT_COLUMNS = {
    "created_at": "created_at",
    "location_name": "location_name"
}
ALLOWED_SORT_ORDERS = {"asc": "ASC", "desc": "DESC"}

def get_all_locations(
    search: int | None = None,
    sort_by: str = "created_at",
    order: str = "asc",
    limit: int = 50,
    offset: int = 0,
) -> list[dict]:
    """Fetch all holiday inventory locations with optional searching, sorting, and pagination.
    Args:
        search: Exact location name to match. Defaults to None.
        sort_by: Column name to sort results by (e.g., "created_at", "bin_no"). Defaults to "created_at".
        order: Sort direction, either "asc" or "desc". Defaults to "asc".
        limit: Maximum number of items to return per page. Defaults to 50
        offset: Number of items to skip before returning results. Defaults to 0
    """

    query = """
        SELECT 
            id, 
            location_name, 
            created_at,
            updated_at,
            deleted_at
        FROM location  
    """
    conditions = []
    params = []

    if search is not None:
        conditions.append("location_name = %s")
        params.append(search)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    safe_column = ALLOWED_SORT_COLUMNS.get(sort_by, "created_at")
    safe_order = ALLOWED_SORT_ORDERS.get(order.lower(), "ASC")

    query += f" ORDER BY {safe_column} {safe_order}, id ASC"

    if limit > 0 and offset > 0:
        query += " LIMIT %s OFFSET %s;"
        params.extend([limit, offset])    
    elif limit > 0:
        query += " LIMIT %s;"
        params.extend([limit])    
    elif offset > 0:
        query += " OFFSET %s;"
        params.extend([offset])    
    else:
        query += ";"
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)
            return cur.fetchall()

def get_location_by_id(location_id=None):
    """Fetch a location by its id
    Args:
        Location_id: numeric: The location id to fetch. Defaults to None
    """

    query = f"""SELECT * FROM LOCATION WHERE ID = {location_id};"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

def post_locations(location_name=None):
    """Insert a new location 
    Args:
        location_name: numeric: The location name. Defaults to None
    """

    query = f"""INSERT INTO LOCATION (LOCATION_NAME) VALUES ({location_name});"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

def patch_location(location_id=None, location_name=None):
    """*Update a location name 
    Args:
        Location_id: numeric: Defaults to None
        Location_name: The location name to update. Defaults to None
    """

    query = f"""UPDATE LOCATION SET location_name = {location_name} WHERE id = {location_id};"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

def delete_location(location_id=None):
    """Delete a location 
    Args:
        Location_id: numeric: Defaults to None
    """

    query = f"""DELETE FROM LOCATION WHERE id = ({location_id});"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
