
#main.py
from fastapi import FastAPI
from database import create_table
from routers import apis, logs
from apscheduler.schedulers.background import BackgroundScheduler # A scheduler that runs in the background to execute tasks at specified intervals
from worker import check_apis

from fastapi.middleware.cors import CORSMiddleware # this helps with cross-origin requests, allowing the frontend to communicate with the backend
# Imports FastAPI's CORS middleware. CORS is a browser security feature that
# controls whether a webpage is allowed to make requests to a different origin
# (different domain, protocol, or port). This middleware tells the browser
# which frontends are allowed to access our FastAPI backend.

app = FastAPI()  #this line creates an instance of the FastAPI class, which is the main entry point for our application. It allows us to define routes, middleware, and other configurations for our API.

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #Allow requests from ANY website.
    allow_credentials=True,  #this allows cookies to be sent with requests. This is important for authentication and session management.
    allow_methods=["*"], #Allow all HTTP methods.
    allow_headers=["*"], #Allow all HTTP headers.
)

app.include_router(apis.router) # Include the API routes from the apis router
app.include_router(logs.router) # Include the logs routes from the logs router


@app.on_event("startup")
def startup_event():
    create_table() # Create the database table when the application starts
    scheduler = BackgroundScheduler() # Create an instance of the BackgroundScheduler
    scheduler.add_job(check_apis, 'interval', minutes=5) # Schedule the check_apis function to run every 5 minutes
    scheduler.start() # Start the scheduler


@app.get("/")
def read_root():
    return {"message": "API monitoring is running!"}





"""
HOW TO RUN:

python -m uvicorn main:app --reload

Open:
http://127.0.0.1:8000/docs
"""