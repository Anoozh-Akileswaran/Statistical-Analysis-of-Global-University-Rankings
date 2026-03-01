import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections
import numpy as np
import matplotlib.ticker as ticker

import psycopg2
from anaconda_navigator.api.external_apps.validation_utils import is_int
from holoviews.examples.gallery.apps.bokeh.game_of_life import counter
from numba.cuda.printimpl import print_item
from setuptools.command.rotate import rotate
from sipbuild.generator.parser.annotations import string
from sqlalchemy.sql import label
from sqlalchemy.sql.type_api import NULLTYPE

# Database connection parameters
host = "localhost"
database = "postgres"
user = "demo2"
password = "mysecretpassword"
port = 54321  # Default is 5432

def subjects():

    university_count_top_twur = {}
    university_count_low_twur = {}
    counter_top = 0
    counter_low = 0

    time = 2018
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
        query2 = """
                       SELECT * FROM additional_information;
                   """
        cursor.execute(query)
        result = cursor.fetchall()






#index 9 -->rank
#The world University ranking
        for r in result:
          if int(r[1]) == time:
                if r[9] is not None:
                    s = r[9]
                    s = s.replace("=", "")

                    if s.isdigit():
                        if(int(s)<=50):
                            university_count_top_twur[r[0]] = int(s)
                            counter_top = counter_top + 1
                        else:
                                university_count_low_twur[r[0]] = int(s)
                                counter_low = counter_low + 1
                    else:
                            university_count_low_twur[r[0]] = s
                            counter_low = counter_low + 1
                else:
                        university_count_low_twur[r[0]] = None
                        counter_low = counter_low + 1




    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)

    # Close the connection
    if connection:
        cursor.close()
        connection.close()
        # print("PostgreSQL connection closed")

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
                    SELECT * FROM subject_offered ;
                    """

        cursor.execute(query)
        result = cursor.fetchall()
        subjects_offered_top = {}
        subjects_offered_low = {}
        for r in result:
            if r[1] == time:
                if r[0] in university_count_top_twur.keys():
                    if r[3] in subjects_offered_top:
                        subjects_offered_top[r[3]] = subjects_offered_top[r[3]] +1
                    else:
                        subjects_offered_top[r[3]] = 1

                else:
                    if r[3] in subjects_offered_low.keys():
                        subjects_offered_low[r[3]] = subjects_offered_low[r[3]] +1
                    else:
                        subjects_offered_low[r[3]] = 1


        sorted_data_top = dict(sorted(subjects_offered_top.items(), key=lambda item:item[1], reverse=True))
        for key, val in sorted_data_top.items():
            sorted_data_top[key] = val *(1/counter_top)
        sorted_data_low = dict(sorted(subjects_offered_low.items(), key=lambda item: item[1], reverse=True))
        for key, val in sorted_data_low.items():
            sorted_data_low[key] = val *(1/counter_low)

        sorted_data_top=collections.OrderedDict(sorted_data_top)
        sorted_data_low = collections.OrderedDict(sorted_data_low)
        # Step 1: Sort both dictionaries by values in descending order
        top_sorted = sorted(sorted_data_top.items(), key=lambda x: x[1], reverse=True)[:5]
        low_sorted = sorted(sorted_data_low.items(), key=lambda x: x[1], reverse=True)[:5]

        # Step 2: Interleave keys and values for plotting
        keys = []
        values = []
        colors = []

        # Interleave the top and low datasets
        for i in range(max(len(top_sorted), len(low_sorted))):
            if i < len(top_sorted):
                keys.append(top_sorted[i][0])
                values.append(top_sorted[i][1] * 100)
                colors.append("skyblue")  # Color for top-ranked

            if i < len(low_sorted):
                keys.append(low_sorted[i][0])
                values.append(low_sorted[i][1] * 100)
                colors.append("red")  # Color for lower-ranked

        # Step 3: Define bar positions
        x = np.arange(len(keys))  # One x position per bar

        # Step 4: Create the plot
        plt.figure(figsize=(20, 6))
        plt.title("Histogram: Top 5 Subjects Offered by Top and Lower Ranked Universities")
        plt.xlabel("Subjects")
        plt.ylabel("Percentage of Universities Offering")

        # Plot bars
        plt.bar(x, values, width=0.4, color=colors)
        bars = plt.bar(x, values, width=0.4, color=colors)

        # Customize ticks and labels
        plt.xticks(x, keys, fontsize=8, rotation=25)
        plt.legend(['Top 50 Ranked', 'Ranked Below 50'])

        # Show the plot
        plt.show()






    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)

    # Close the connection
    if connection:
        cursor.close()
        connection.close()
        # print("PostgreSQL connection closed")




















def main():
    subjects()


if __name__ == "__main__":
    main()