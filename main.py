from fastapi import FastAPI 
from database import get_connection
import sqlite3

app = FastAPI()

@app.get("/empleo")
def empleo_total():
    conn = get_connection()
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute(""" 
        SELECT * FROM empleo
    """)
    
    rows = cursor.fetchall()
    
    return  [dict(row) for row in rows]