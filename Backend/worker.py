#worker.py

import requests #sends HTTP requests to websites/APIs to check their status and response times
import time  # used to measure how long API requests take
from database import create_connection

def check_apis():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM monitored_apis WHERE is_active = 1") #fetch all active APIs from the database
    apis = cursor.fetchall()

    for api in apis:
        start = time.time() # records the start time before sending the API request
        
        try:
            response = requests.get(api["url"], timeout=10) #sends a GET request to the API's URL and stores the response in the response variable.
            status_code = response.status_code #stores the HTTP status code returned by the API in the status_code variable.
            success = status_code < 400 #determines whether the API request was successful based on the status code. If the status code is less than 400, it is considered a success, and the success variable will be set to True; otherwise, it will be set to False.
        
        except Exception:
            status_code = 0 # If an exception occurs during the API request (e.g., network error, timeout), we set the status_code to 0 to indicate that the request failed and we were unable to retrieve a valid status code from the API.
            success = False # We also set success to False in this case, indicating that the API check was not successful due to the exception.
        
        end = time.time() # records the current time after the API responds.
        response_time = int((end - start) * 1000) #calculates the response time in milliseconds by subtracting the start time from the end time, multiplying the result by 1000 to convert it to milliseconds, and converting it to an integer.
        
        # Store the monitoring result in the database
        cursor.execute(
            "INSERT INTO monitoring_logs (api_id, status_code, response_time, success) VALUES (?, ?, ?, ?)",
            (api["id"], status_code, response_time, success)
        )


        # print(status_code)
        # print(success)
        # print(response_time)

    conn.commit() #commits the transaction to save the changes to the database.

    conn.close()
    
    print("Health check done")
