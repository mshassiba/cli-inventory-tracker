import psycopg2
import sys
import os
from dotenv import load_dotenv

class DBManager:
        
    def __init__(self):
        self._connection = self._connect()

    def _connect(self):
        load_dotenv()
        
        try:
            conn = psycopg2.connect(
                dbname = os.getenv("DATABASE_NAME"),
                user = os.getenv("DATABASE_USER"),
                password = os.getenv("DATABASE_PASSWORD"),
                host = os.getenv("DATABASE_HOST"),
                port = os.getenv("DATABASE_PORT")
            )
            return conn
        except Exception as e:
            print(f"Connection Failed !! Error: {e}")
            sys.exit(1)
        
    def __del__(self):
        if self._connection:
            self._connection.close()
            print("Database connection has been closed")
            
    @property
    def connection(self):
        return self._connection
    
    @connection.setter
    def connection(self, connection):
        self._connection = connection