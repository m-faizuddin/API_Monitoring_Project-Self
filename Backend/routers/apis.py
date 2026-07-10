#apis.py
from fastapi import APIRouter, HTTPException
from database import create_connection
from models.api_target import APICreate, APIUpdate, APIStatus


router = APIRouter() #this line creates an instance of the APIRouter class from the FastAPI library. The APIRouter class is used to define a group of related API routes that can be included in the main application. By creating a router instance, we can organize our API endpoints into logical groups and easily include them in the main application using the app.include_router() method. This helps keep our code modular and maintainable, especially as our application grows in complexity.

# @router.get("/apis")
# def get_apis():
#     return {"message": "apis route works"}


@router.post("/apis")
def add_api(data: APICreate):
    conn = create_connection()
    cursor = conn.cursor() #connect to the database and create a cursor object to execute SQL queries.
    cursor.execute("INSERT INTO monitored_apis (name, url) VALUES (?, ?)", (data.name, data.url))

    conn.commit()
    conn.close()

    return {"message": "API added successfully!"}
   


@router.get("/apis")
def get_apis():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM monitored_apis")
    rows = cursor.fetchall()
    
    conn.close()

    results = []
    for row in rows:
        results.append(row)


    return results

@router.put("/apis/{api_id}")
def update_api(api_id: int, data: APIUpdate):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM monitored_apis WHERE id = ?", (api_id,))
    row = cursor.fetchone() # Check if the API exists before updating
    # This line executes a SQL query to retrieve a single row from the monitored_apis table in the database based on the provided api_id. The cursor.execute() method is used to execute the SQL query, and the result is stored in the variable row. The fetchone() method is then called on the cursor object to retrieve the first row returned by the query and store it in the row variable as a tuple. If no row is found with the specified api_id, the row variable will be None.


    if not row: #if not row means if the API with the given id does not exist, we raise an HTTPException with a 404 status code and a message indicating that the API was not found. This allows the client to understand that the requested resource does not exist and handle the error accordingly.
        conn.close()
        raise HTTPException(status_code=404, detail="API not found")

    cursor.execute("UPDATE monitored_apis SET name = ?, url = ? WHERE id = ?", (data.name, data.url, api_id))

    conn.commit()
    conn.close()

    return {"message": "API updated successfully!"}


@router.patch("/apis/{api_id}/status")
def update_status(api_id: int, data: APIStatus):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM monitored_apis WHERE id = ?", (api_id,))
    row = cursor.fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="API not found")
    
    cursor.execute("UPDATE monitored_apis SET is_active = ? WHERE id = ?", (data.is_active, api_id))
    conn.commit()
    conn.close()

    message = "API marked"

    if(data.is_active):
        message += " active"
    else:
        message += " inactive"
    return {"message": message}


@router.delete("/apis/{api_id}")
def delete_api(api_id: int):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM monitored_apis WHERE id = ?", (api_id,))
    row = cursor.fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="API not found")
    
    cursor.execute("DELETE FROM monitored_apis WHERE id = ?", (api_id,))
    conn.commit()
    conn.close()
    return {"message": "API deleted successfully!"}
