import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections
import numpy as np
import matplotlib.ticker as ticker

import psycopg2
from anaconda_navigator.api.external_apps.validation_utils import is_int
from numba.cuda.printimpl import print_item
from sipbuild.generator.parser.annotations import string
from sqlalchemy.sql import label
from sqlalchemy.sql.type_api import NULLTYPE

# Database connection parameters
host = "localhost"
database = "postgres"
user = "demo2"
password = "mysecretpassword"
port = 54321  # Default is 5432

def grants():

    university_count_top_twur = {}
    university_count_low_twur = {}
    university_count_top_ar = {}
    university_count_low_ar = {}
    time  = 2023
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

        cursor.execute(query2)
        result2 = cursor.fetchall()





#index 9 -->rank
#The world University ranking
        for r in result:
          if int(r[1]) == time:
                if r[9] is not None:
                    s = r[9]
                    s=s.replace("=", "")

                    if s.isdigit():
                        if(int(s)<=50):
                            university_count_top_twur[r[0]] = int(s)
                        else:
                                university_count_low_twur[r[0]] = int(s)
                    else:
                            university_count_low_twur[r[0]] = s
                else:
                        university_count_low_twur[r[0]] = None



#Academic Ranking
       # print(result2)
        for rs in result2:

            if int(rs[1]) == time:
                if rs[4] is not None:
                    if rs[4].isdigit():
                        if (int(rs[4]) <= 50):

                                university_count_top_ar[rs[0]] = int(rs[4])
                        else:
                                university_count_low_ar[rs[0]] = int(rs[4])
                    else:
                            university_count_low_ar[rs[0]] = rs[4]
                else:
                        university_count_low_ar[rs[0]] = rs[4]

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
                        SELECT grant_to.name,grant_to.ranking_type, count(grant_to.name), sum(grant_to.finalgrantaward) as sum
                        FROM grant_to
                        group by grant_to.name, grant_to.ranking_type
                        order by sum DESC;
                    """

        cursor.execute(query)
        result = cursor.fetchall()

        #print(university_count_top_ar)
        #print(university_count_low_ar)
        #print(university_count_top_twur)
        #print(university_count_low_twur)
        grants = {}
        counter = 0
        for r in result:

            if r[1] == 'Academic_Ranking':

                if r[0] in university_count_top_ar.keys():
                    counter = counter + 1
                    grants[r[0]] = [university_count_top_ar[r[0]], r[2], r[3], 'higher']

                elif r[0] in university_count_low_ar.keys():
                    counter = counter + 1
                    grants[r[0]] = [university_count_low_ar[r[0]], r[2], r[3], 'lower']
            else:

                if r[0] in university_count_top_twur.keys():
                    counter = counter + 1
                    grants[r[0]] = [university_count_top_twur[r[0]], r[2], r[3], 'higher']
                elif r[0] in university_count_low_twur.keys():
                    counter = counter + 1
                    grants[r[0]] = [university_count_low_twur[r[0]], r[2], r[3], 'lower']

        sorted_data = dict(sorted(grants.items(), key=lambda item: float(item[1][2].replace("$", "").replace(",", "")),reverse=True))
        print(sorted_data)
        grant_high_amount = []
        grant_high_times = []
        grant_low_amount = []
        grant_low_times = []
        for key, val in sorted_data.items():
            if val[3]=='higher':
                grant_high_amount.append(float(val[2].replace("$", "").replace(",", "")))
                grant_high_times.append(val[1])
            else:
                grant_low_amount.append(float(val[2].replace("$", "").replace(",", "")))
                grant_low_times.append(val[1])

        plt.scatter(grant_high_times, grant_high_amount, color='hotpink')
        plt.scatter(grant_low_times, grant_low_amount, color='#88c999')
        plt.legend(["Top 50 ranked Universities" , "Below 50 ranked Universities"])
        plt.xlabel("Total number of grants approved")
        plt.ylabel("Total amount of money granted in US Dollar $")
        plt.title("Scatter plot of US Grants")
        plt.show()





        print(sorted_data)
    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)

    # Close the connection
    if connection:
        cursor.close()
        connection.close()
        # print("PostgreSQL connection closed")




















def main():
    grants()


if __name__ == "__main__":
    main()