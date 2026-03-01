import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections
import numpy as np
import matplotlib.ticker as ticker
import psycopg2
from sqlalchemy import create_engine, MetaData, Table
host = "localhost"
database = "postgres"
user = "demo2"
password = "mysecretpassword"
port = 54321  # Default is 5432

DATABASE_URL = "postgresql://demo2:mysecretpassword@localhost:54321/postgres"
seleced_item = 0
# Initialize SQLAlchemy engine
engine = create_engine(DATABASE_URL)

def top_universities():


    try:
        # Connect to PostgreSQL
        connection = psycopg2.connect(
            host=host,
            database=database,
            user=user,
            password=password,
            port=port
        )
        print("Connection successful")

        # Create a cursor object to interact with the database
        cursor = connection.cursor()

        query = """
                SELECT distinct (region) FROM region;
            """
        update_query = """
                               UPDATE region set region = %s
                               where region = %s;
                           """

        cursor.execute(query)
        result = cursor.fetchall()
        with engine.connect() as connection:



            for r in result:

                if get_close_matches(r[0].lower(), ["United States"], n=1, cutoff=0.65):
                    print(r[0])
                    connection.execute(update_query, ('United States', r[0]))
                    #print(updated)

                if get_close_matches(r[0].lower(), ["United Kingdom"], n=1, cutoff=0.65):
                    print(r[0])
                    connection.execute(update_query, ('United Kingdom', r[0]))
                    #print(updated)



    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)




def main():
    top_universities()


if __name__ == "__main__":
    main()


##DO it in CSV file