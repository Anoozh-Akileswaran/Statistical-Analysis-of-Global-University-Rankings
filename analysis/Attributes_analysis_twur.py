
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections
import numpy as np

import psycopg2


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
                SELECT * FROM "additional_information_theWorldUniversities";
            """

        cursor.execute(query)

        result = cursor.fetchall()
        counter_top = 0
        counter_low = 0
        attributes_count_top["scores_research"] = 0
        attributes_count_top["scores_teaching"] = 0
        attributes_count_top["scores_industry_income"] = 0
        attributes_count_top["scores_international_outlook"] = 0
        attributes_count_top["scores_citations"] = 0
        attributes_count_low["scores_research"] = 0
        attributes_count_low["scores_teaching"] = 0
        attributes_count_low["scores_industry_income"] = 0
        attributes_count_low["scores_international_outlook"] = 0
        attributes_count_low["scores_citations"] = 0



        for r in result:
            if r[1] == 2012:
                if r[9] is not None:
                    if r[9].isdigit():
                        if(int(r[9])<=50):
                            counter_top = counter_top + 1

                            if r[3] is not None and isfloat(r[3]):
                                attributes_count_top["scores_research"] = attributes_count_top["scores_research"]+ float(r[3])
                            if r[4] is not None and isfloat(r[4]):
                                attributes_count_top["scores_teaching"] = attributes_count_top["scores_teaching"] + float(r[4])
                            if r[5] is not None and isfloat(r[5]):
                                attributes_count_top["scores_industry_income"] = attributes_count_top["scores_industry_income"] + float(r[5])
                            if r[6] is not None and isfloat(r[6]):
                                attributes_count_top["scores_international_outlook"] = attributes_count_top["scores_international_outlook"] + float(r[6])
                            if r[7] is not None and isfloat(r[7]):
                                attributes_count_top["scores_citations"]= attributes_count_top["scores_citations"] + float(r[7])

                        else:
                            counter_low = counter_low + 1
                            if r[3] is not None and isfloat(r[3]):
                                attributes_count_low["scores_research"] = attributes_count_low[
                                                                              "scores_research"] + float(r[3])
                            if r[4] is not None and isfloat(r[4]):
                                attributes_count_low["scores_teaching"] = attributes_count_low[
                                                                              "scores_teaching"] + float(r[4])
                            if r[5] is not None and isfloat(r[5]):
                                attributes_count_low["scores_industry_income"] = attributes_count_low[
                                                                                     "scores_industry_income"] + float(
                                    r[5])
                            if r[6] is not None and isfloat(r[6]):
                                attributes_count_low["scores_international_outlook"] = attributes_count_low[
                                                                                           "scores_international_outlook"] + float(
                                    r[6])
                            if r[7] is not None and isfloat(r[7]):
                                attributes_count_low["scores_citations"] = attributes_count_low[
                                                                               "scores_citations"] + float(r[7])

                    else:
                         counter_low = counter_low + 1
                         if r[3] is not None and isfloat(r[3]):
                             attributes_count_low["scores_research"] = attributes_count_low["scores_research"] + float(
                                 r[3])
                         if r[4] is not None and isfloat(r[4]):
                             attributes_count_low["scores_teaching"] = attributes_count_low["scores_teaching"] + float(
                                 r[4])
                         if r[5] is not None and isfloat(r[5]):
                             attributes_count_low["scores_industry_income"] = attributes_count_low[
                                                                                  "scores_industry_income"] + float(
                                 r[5])
                         if r[6] is not None and isfloat(r[6]):
                             attributes_count_low["scores_international_outlook"] = attributes_count_low[
                                                                                        "scores_international_outlook"] + float(
                                 r[6])
                         if r[7] is not None and isfloat(r[7]):
                             attributes_count_low["scores_citations"] = attributes_count_low[
                                                                            "scores_citations"] + float(r[7])
                else:
                    counter_low = counter_low + 1
                    if r[3] is not None and isfloat(r[3]):
                        attributes_count_low["scores_research"] = attributes_count_low["scores_research"] + float(r[3])
                    if r[4] is not None and isfloat(r[4]):
                        attributes_count_low["scores_teaching"] = attributes_count_low["scores_teaching"] + float(r[4])
                    if r[5] is not None and isfloat(r[5]):
                        attributes_count_low["scores_industry_income"] = attributes_count_low[
                                                                             "scores_industry_income"] + float(r[5])
                    if r[6] is not None and isfloat(r[6]):
                        attributes_count_low["scores_international_outlook"] = attributes_count_low[
                                                                                   "scores_international_outlook"] + float(
                            r[6])
                    if r[7] is not None and isfloat(r[7]):
                        attributes_count_low["scores_citations"] = attributes_count_low["scores_citations"] + float(
                            r[7])



        for key, value in attributes_count_top.items():
              temp = attributes_count_top[key]
              attributes_count_top[key] = temp *(1/counter_top)

        for key, value in attributes_count_low.items():
              temp = attributes_count_low[key]
              attributes_count_low[key] = temp *(1/counter_low)

        print(attributes_count_top)
        print(counter_top)
        print(attributes_count_low)
        print(counter_low)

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
    plt.title("Average Attribute Values for the World University Ranking")
    plt.legend()

    # Show the plot
    plt.show()


def main():
    mean()


if __name__ == "__main__":
    main()