# FastAPI Address Book API

This project implements an Address Book API using FastAPI.

Features:
- Create address
- Update address
- Delete address
- Retrieve nearby addresses based on coordinates
- SQLite database
- Distance calculation using geopy

Technologies:
- FastAPI
- SQLAlchemy
- SQLite
- Geopy

Installation:

pip install -r requirements.txt

Run Application:

uvicorn app.main:app --reload

API Documentation:

http://127.0.0.1:8000/docs