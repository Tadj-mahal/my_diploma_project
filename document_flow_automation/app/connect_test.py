import psycopg2
from psycopg2 import OperationalError

def create_connection():
    try:
        connection = psycopg2.connect(
            dbname="document_management",
            user="postgres",
            password="jamil2003",
            host="localhost",
            port="5432"
        )
        print("Connection successful")
    except OperationalError as e:
        print(f"Error: {e}")

create_connection()