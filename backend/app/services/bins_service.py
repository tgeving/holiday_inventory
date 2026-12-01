from backend.app.database import get_db_connection

ALLOWED_SORT_COLUMNS = {
    "created_at": "created_at",
    "bin_no": "bin_no"
}
ALLOWED_SORT_ORDERS = {"asc": "ASC", "desc": "DESC"}

def get_all_bins(
    search: int | None = None,
    sort_by: str = "created_at",
    order: str = "asc",
    limit: int = 50,
    offset: int = 0,
) -> list[dict]:
    """Fetch all holiday inventory bins with optional searching, sorting, and pagination.
    Args:
        search: Exact bin number to match. Defaults to None.
        sort_by: Column name to sort results by (e.g., "created_at", "bin_no"). Defaults to "created_at".
        order: Sort direction, either "asc" or "desc". Defaults to "asc".
        limit: Maximum number of items to return per page. Defaults to 50
        offset: Number of items to skip before returning results. Defaults to 0
    """

    query = """
        SELECT 
            id, 
            bin_no, 
            created_at,
            updated_at,
            deleted_at
        FROM bin  
    """
    conditions = []
    params = []

    if search is not None:
        conditions.append("bin_no = %s")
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

def get_bin_by_id(bin_id=None, bin_name=None):
    """Fetch a bin by its id
    Args:
        Bin_id: numeric: The bin id to fetch. Defaults to None
    """

    query = f"""SELECT * FROM BIN WHERE ID = {bin_id};"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

def post_bin(bin_name=None):
    """Insert a new bin name
    Args:
        Bin_name: string: The bin name. Defaults to None
    """

    query = f"""INSERT INTO BIN (BIN_NO) VALUES ({bin_name});"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

def patch_bin(bin_id=None, bin_name=None):
    """*Update a bin name 
    Args:
        Bin_id: numeric: Defaults to None
        Bin_name: string: The bin name to update. Defaults to None
    """

    query = f"""UPDATE BIN SET bin_no = {bin_name} WHERE id = {bin_id};"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

def delete_bin(bin_id=None):
    """Delete a bin 
    Args:
        Bin_id: numeric: Defaults to None
    """

    query = f"""DELETE FROM BIN WHERE id = ({bin_id});"""

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
