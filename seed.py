import pandas as pd
from database import get_connection

if __name__ == "__main__" : 
    df = pd.read_csv("empleo_sectores_total.csv")

    conn = get_connection()

    df.to_sql("empleo", conn, if_exists = "replace", index= False)

    conn.commit()
    conn.close()
    
    print("tabla empleo creada")