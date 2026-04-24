from fastapi import FastAPI 
from database import get_connection
import sqlite3

app = FastAPI()

@app.get("/empleo")
def empleo_total():
    conn = get_connection()
    conn.row_factory = sqlite3.row_factory

    cursor = conn.cursor()
    cursor.execute(""" 
        SELECT * FROM empleo
    """)

    return  cursor.fetchall()