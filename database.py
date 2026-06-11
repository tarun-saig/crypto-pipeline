import os 
import psycopg2 
from dotenv import load_dotenv

load_dotenv()
connection_string = os.getenv("DATABASE_URL")

def connectionSetup():
    connection = psycopg2.connect(connection_string)
    cursor = connection.cursor()
    return cursor, connection

def createTable():
    cursor, connection = connectionSetup()
    query = """ 
    CREATE TABLE IF NOT EXISTS crypto_prices(
        id SERIAL PRIMARY KEY,
        coin VARCHAR, 
        price DECIMAL, 
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )    
    """
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()
    print("Table checked/created successfully!")

def insertRecordsIntoCryptoTable(coin, price):
    iquery = """
      INSERT INTO crypto_prices (coin, price)
      VALUES (%s, %s);
    """
    data = (coin, price)
    return iquery, data

createTable()