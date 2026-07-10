#logs.py 
from fastapi import APIRouter, HTTPException
from database import create_connection

router = APIRouter()

@router.get("/apis/{api_id}/logs")
def get_logs(api_id: int):
    conn = create_connection()
    cursor = conn.cursor()

    # Check if API exists
    cursor.execute(
        "SELECT * FROM monitored_apis WHERE id = ?",
        (api_id,)
    )

    # fetchone() retrieves the first matching row from the query.
    # Because row_factory is set to sqlite3.Row, the row behaves like a dictionary.
    # If no matching row exists, row will be None.
    
    row = cursor.fetchone() 
    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="API not found")
    # Retrieve logs for the specified API
    cursor.execute(
        "SELECT * FROM monitoring_logs WHERE api_id = ? ORDER BY checked_at DESC",
        (api_id,)
    )
    logs = cursor.fetchall()

    result = []
    for log in logs:
        result.append(dict(log))  
    
    conn.close()
    return result

@router.get("/apis/{api_id}/stats")
def get_stats(api_id: int):

    conn = create_connection()
    cursor = conn.cursor()

    # Check if API exists
    cursor.execute(
        "SELECT * FROM monitored_apis WHERE id = ?",
        (api_id,)
    )

    row = cursor.fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="API not found")

    # Count total logs/checks for this API
    cursor.execute(
        "SELECT COUNT(*) AS total FROM monitoring_logs WHERE api_id = ?",
        (api_id,)
    )

    row = cursor.fetchone()
    total = row["total"]

    # Count successful checks for this API
    cursor.execute(
        "SELECT COUNT(*) AS success_count FROM monitoring_logs WHERE api_id = ? AND success = 1",
        (api_id,)
    )

    row = cursor.fetchone()
    success = row["success_count"]

    # uptime = round(success/total * 100, 2) if total > 0 else 0 

    if total > 0:
        uptime = round((success/total) * 100, 2)
    else:
        uptime = 0

    
    #calculate average response time for this API
    cursor.execute(
        "SELECT AVG(response_time) AS avg_response FROM monitoring_logs WHERE api_id = ?",
        (api_id,)
    )
    row = cursor.fetchone()
    avg_response = row["avg_response"]

     # Handle case where there are no logs yet
    if avg_response is None:
        avg_response = 0
    
    avg_response = round(avg_response, 2)


    conn.close()

    return {
        "total_checks": total,
        "successful_checks": success,
        "uptime_percentage": uptime,
        "average_response_time": avg_response  
    }    

# @router.post("/apis/{api_id}/test-log")
# def add_test_log(api_id: int):

#     conn = create_connection()
#     cursor = conn.cursor()

#     # Check if API exists
#     cursor.execute(
#         "SELECT * FROM monitored_apis WHERE id = ?",
#         (api_id,)
#     )

#     row = cursor.fetchone()

#     if not row:
#         conn.close()
#         raise HTTPException(status_code=404, detail="API not found")

#     # Insert fake monitoring log
#     cursor.execute("""
#         INSERT INTO monitoring_logs
#         (api_id, status_code, response_time, success)
#         VALUES (?, ?, ?, ?)
#     """, (api_id, 200, 120, True))

#     conn.commit()
#     conn.close()

#     return {"message": "Test log added successfully"}

