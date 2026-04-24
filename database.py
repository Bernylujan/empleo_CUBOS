import sqlite3

def get_connection():
    conn = sqlite3.connect("empleo.db")
    return conn

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS empleo(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            año INTEGER,
            mes INTEGER,
            sector TEXT,
            empleo INTEGER
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__" : 
    create_table()
    print("tabla empleo creada")

        
        
