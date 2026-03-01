
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections

import psycopg2
import numpy as np


# Database connection parameters
host = "localhost"
database = "postgres"
user = "demo2"
password = "mysecretpassword"
port = 54321  # Default is 5432


def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False



def mean():
    attributes_count_top = {}
    attributes_count_low = {}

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
                SELECT * FROM additional_information;
            """

        cursor.execute(query)

        result = cursor.fetchall()
        counter_top = 0
        counter_low = 0
        attributes_count_top["indicator_pcp"] = 0
        attributes_count_top["indicator_award"] = 0
        attributes_count_top["indicator_hici"] = 0
        attributes_count_top["indicator_pub"] = 0
        attributes_count_top["indicator_ns"] = 0
        attributes_count_top["indicator_alumni"] = 0
        attributes_count_low["indicator_pcp"] = 0
        attributes_count_low["indicator_award"] = 0
        attributes_count_low["indicator_hici"] = 0
        attributes_count_low["indicator_pub"] = 0
        attributes_count_low["indicator_ns"] = 0
        attributes_count_low["indicator_alumni"] =0


        for r in result:
            if r[1] == 2010:
                if r[4] is not None:
                    if r[4].isdigit():
                        if(int(r[4])<=50):
                            counter_top = counter_top + 1
                            if r[9] is not None and isfloat(r[9]):
                                attributes_count_top["indicator_pcp"] = attributes_count_top["indicator_pcp"]+ float(r[9].strip("'"))
                            if r[10] is not None and isfloat(r[10]):
                                attributes_count_top["indicator_award"] = attributes_count_top["indicator_award"] + float(r[10].strip("'"))
                            if r[11] is not None and isfloat(r[11]):
                                attributes_count_top["indicator_hici"] = attributes_count_top["indicator_hici"] + float(r[11].strip("'"))
                            if r[12] is not None and isfloat(r[12]):
                                attributes_count_top["indicator_pub"] = attributes_count_top["indicator_pub"] + float(r[12].strip("'"))
                            if r[13] is not None and isfloat(r[13]):
                                attributes_count_top["indicator_ns"] = attributes_count_top["indicator_ns"] + float(r[13].strip("'"))
                            if r[14] is not None and isfloat(r[14]):
                                attributes_count_top["indicator_alumni"] = attributes_count_top["indicator_alumni"] + float(r[14].strip("'"))
                        else:
                             counter_low = counter_low + 1
                             if r[9] is not None and isfloat(r[9]):
                                 attributes_count_low["indicator_pcp"] = attributes_count_low["indicator_pcp"] + float(r[9].strip("'"))
                             if r[10] is not None and isfloat(r[10]):
                                 attributes_count_low["indicator_award"] = attributes_count_low["indicator_award"] + float(r[10].strip("'"))
                             if r[11] is not None and isfloat(r[11]):
                                 attributes_count_low["indicator_hici"] = attributes_count_low["indicator_hici"] + float(r[11].strip("'"))
                             if r[12] is not None and isfloat(r[12]):
                                 attributes_count_low["indicator_pub"] = attributes_count_low["indicator_pub"] + float(r[12].strip("'"))
                             if r[13] is not None and isfloat(r[13]):
                                 attributes_count_low["indicator_ns"] = attributes_count_low["indicator_ns"] + float(r[13].strip("'"))
                             if r[14] is not None and isfloat(r[14]):
                                 attributes_count_low["indicator_alumni"] = attributes_count_low["indicator_alumni"] + float(r[14].strip("'"))
                    else:
                         counter_low = counter_low + 1
                         if r[9] is not None and isfloat(r[9]):
                             attributes_count_low["indicator_pcp"] = attributes_count_low["indicator_pcp"] + float(r[9].strip("'"))
                         if r[10] is not None and isfloat(r[10]):
                             attributes_count_low["indicator_award"] = attributes_count_low["indicator_award"] + float(r[10].strip("'"))
                         if r[11] is not None and isfloat(r[11]):
                             attributes_count_low["indicator_hici"] = attributes_count_low["indicator_hici"] + float(r[11].strip("'"))
                         if r[12] is not None and isfloat(r[12]):
                             attributes_count_low["indicator_pub"] = attributes_count_low["indicator_pub"] + float(r[12].strip("'"))
                         if r[13] is not None and isfloat(r[13]):
                             attributes_count_low["indicator_ns"] = attributes_count_low["indicator_ns"] + float(r[13].strip("'"))
                         if r[14] is not None and isfloat(r[14]):
                             attributes_count_low["indicator_alumni"] = attributes_count_low["indicator_alumni"] + float(r[14].strip("'"))
                else:
                    counter_low = counter_low + 1
                    if r[9] is not None and isfloat(r[9]):
                        attributes_count_low["indicator_pcp"] = attributes_count_low["indicator_pcp"] + float(r[9].strip("'"))
                    if r[10] is not None and isfloat(r[10]):
                        attributes_count_low["indicator_award"] = attributes_count_low["indicator_award"] + float(r[10].strip("'"))
                    if r[11] is not None and isfloat(r[11]):
                        attributes_count_low["indicator_hici"] = attributes_count_low["indicator_hici"] + float(r[11].strip("'"))
                    if r[12] is not None and isfloat(r[12]):
                        attributes_count_low["indicator_pub"] = attributes_count_low["indicator_pub"] + float(r[12].strip("'"))
                    if r[13] is not None and isfloat(r[13]):
                        attributes_count_low["indicator_ns"] = attributes_count_low["indicator_ns"] + float(r[13].strip("'"))
                    if r[14] is not None and isfloat(r[14]):
                        attributes_count_low["indicator_alumni"] = attributes_count_low["indicator_alumni"] + float(r[14].strip("'"))

        print(attributes_count_top)
        print(counter_top)

        print(attributes_count_low)
        print(counter_low)


        for key, value in attributes_count_top.items():
              temp = attributes_count_top[key]
              attributes_count_top[key] = temp *(1/counter_top)

        for key, value in attributes_count_low.items():
              temp = attributes_count_low[key]
              attributes_count_low[key] = temp *(1/counter_low)

        print(attributes_count_top)
        print(attributes_count_low)

    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)

    finally:
        # Close the connection
        if connection:
            cursor.close()
            connection.close()
            #print("PostgreSQL connection closed")

    # Keys and values
    keys = list(attributes_count_low.keys())
    values_low = list(attributes_count_low.values())
    values_top = list(attributes_count_top.values())

    # Define bar width
    bar_width = 0.4
    x = np.arange(len(keys))  # X positions for the keys

    # Create the plot
    plt.figure(figsize=(10, 6))

    # Bars for "ranked lower than 50"
    plt.bar(x - bar_width / 2, values_low, width=bar_width, color='skyblue', label='Ranked lower than 50',
            align='center')

    # Bars for "ranked higher than 50"
    plt.bar(x + bar_width / 2, values_top, width=bar_width, color='red', label='Ranked higher than 50', align='center')

    # Add labels, title, and legend
    plt.xticks(x, keys)  # Set the x-axis tick labels to the keys
    plt.xlabel("Attributes")
    plt.ylabel("Average Values")
    plt.title("Average Attribute Values for Academic Ranking")
    plt.legend()

    # Show the plot
    plt.show()



def main():
    mean()


if __name__ == "__main__":
    main()