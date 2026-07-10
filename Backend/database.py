
#database.py

import sqlite3

DB_PATH = 'database/monitor.db'

def create_connection():
    # """Create a database connection to the SQLite database specified by DB_PATH."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row # This allows us to access columns by name instead of index
    return conn

def create_table():
    # """Create the monitored_apis table if it doesn't exist."""
    conn = create_connection()
    cursor = conn.cursor() # Create a cursor object to execute SQL queries. A cursor is an object that allows us to interact with the database and execute SQL commands. It provides methods for executing SQL statements and retrieving results from the database.

    #this table will store the APIs that we want to monitor, including their name, URL, creation timestamp, and active status. The id column is an auto-incrementing primary key that uniquely identifies each record in the monitored_apis table. The name and url columns are required fields, while created_at and is_active have default values. The created_at column will automatically store the timestamp of when a new record is inserted, and the is_active column can be used to indicate whether a monitor is active or not. This allows us to keep a history of monitors while still being able to filter out inactive ones in our application logic.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS monitored_apis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            url TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    ''')

    #this table will store the monitoring logs for each API, including the status code, response time, success status, and the timestamp of when the check was performed. The id column is an auto-incrementing primary key that uniquely identifies each record in the monitoring_logs table. The api_id column is a foreign key that references the id column in the monitored_apis table, establishing a relationship between the two tables. The status_code column stores the HTTP status code returned by the API during monitoring, while the response_time column records the time taken to receive a response from the API. The success column indicates whether the monitoring check was successful or not, and the checked_at column automatically stores the timestamp of when a new record is inserted.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monitoring_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        api_id INTEGER NOT NULL,
        status_code INTEGER,
        response_time INTEGER,
        success BOOLEAN,
        checked_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (api_id) REFERENCES monitored_apis(id) 
    )
    """)
            

    #id is an auto-incrementing primary key that uniquely identifies each record in the monitored_apis table.
    #name and url are required fields, while created_at and is_active have default values. The table will only be created if it does not already exist in the database.
    #created_at will automatically store the timestamp of when a new record is inserted, and is_active can be used to indicate whether a monitor is active or not.
    #is_active is useful for soft-deleting records without actually removing them from the database, allowing you to keep a history of monitors while still being able to filter out inactive ones in your application logic.

    #id is an auto-incrementing primary key that uniquely identifies each record in the monitoring_logs table.
    #api_id is a foreign key that references the id column in the monitored_apis table, establishing a relationship between the two tables.
    #status_code stores the HTTP status code returned by the API during monitoring, while response_time records the time taken to receive a response from the API. The success column indicates whether the monitoring check was successful or not, and checked_at automatically stores the timestamp of when a new record is inserted.
    #response_time is stored as an integer representing the time taken to receive a response from the API in milliseconds. This allows for easy calculation and analysis of response times for monitoring purposes. 
    #success is stored as a boolean value, indicating whether the monitoring check was successful (true) or not (false). This can be used to quickly filter and analyze monitoring results based on their success status.
    #FOREIGN KEY (api_id) REFERENCES monitored_apis(id) establishes a foreign key constraint between the monitoring_logs table and the monitored_apis table. This means that the api_id column in the monitoring_logs table must contain values that exist in the id column of the monitored_apis table. This helps maintain referential integrity between the two tables, ensuring that each log entry is associated with a valid API record.   

    conn.commit()
    conn.close()
