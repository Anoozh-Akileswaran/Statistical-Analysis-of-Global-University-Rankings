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

def top_universities():
    countries_count_top = {}
    countries_count_low = {}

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
        counter = 0

        for r in result:
            counter = counter + 1
            if r[4] is not None:
                if r[4].isdigit():
                    if(int(r[4])<=50):

                        if r[6] in countries_count_top.keys():
                            countries_count_top[r[6]] = countries_count_top[r[6]] + 1
                        else:
                            countries_count_top[r[6]] = 1
                    else:
                        if r[6] in countries_count_low.keys():
                            countries_count_low[r[6]] = countries_count_low[r[6]] + 1
                        else:
                            countries_count_low[r[6]] = 1
                else:
                    if r[6] in countries_count_low.keys():
                        countries_count_low[r[6]] = countries_count_low[r[6]] + 1
                    else:
                        countries_count_low[r[6]] = 1
            else:
                if r[6] in countries_count_low.keys():
                    countries_count_low[r[6]] = countries_count_low[r[6]] + 1
                else:
                    countries_count_low[r[6]] = 1

    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)





    correct_name = "United States of America"
    #print(counter)
    # Correct the keys
    corrected_data_top = {}


    for key, value in countries_count_top.items():
        if get_close_matches(key.lower(), ["united states"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity
           # print("key", key, "value", value)
            corrected_data_top["United States of America"] = corrected_data_top.get("United States of America",
                                                                                    0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["china"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity
            #print("key", key, "value", value)
            corrected_data_top["China"] = corrected_data_top.get("China", 0) + value  # Aggregate values

        else:
            corrected_data_top[key] = value

    # ----------------------------------------------------------
    print(corrected_data_top)
    sorted_data = sorted(corrected_data_top.items(), key=lambda kv: kv[1], reverse=True)
    sorted_data = collections.OrderedDict(sorted_data)

    # Separate keys and values for plotting
    keys = list(sorted_data.keys())
    keys[0] = "US"
    keys[1] = "UK"
    values = list(sorted_data.values())



    #----------------------------------------------
    corrected_data_low = {}
    for key, value in countries_count_low.items():
        if get_close_matches(key.lower(), ["united states"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity

            corrected_data_low["United States of America"] = corrected_data_low.get("United States of America", 0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["china"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity

            corrected_data_low["China"] = corrected_data_low.get("China", 0) + value  # Aggregate values

        else:
            corrected_data_low[key] = value

    #----------------------------------------------------------


    # Remove top universities in low-list
    for key in corrected_data_top.keys():
        if key in corrected_data_low:
            corrected_data_low.pop(key)
    cursor = connection.cursor()

    query = """
                   SELECT unesco.Time, unesco.country, unesco.value, unesco.Indicator
                   From unesco
                   WHERE unesco.indicator = 'Gross enrolment ratio, primary to tertiary, both sexes (%)';
               """

    cursor.execute(query)
    result = cursor.fetchall()
    enrolement_top = 0
    enrolement_low = 0
    top_countries = 0
    low_countries = 0
    years_list = {}
    for i in range(2003,2023,1):
        years_list[i] = 0
        for val in result:
            if int(val[0]) == i and  val[2] is not None:
                if val[1] in corrected_data_top.keys():
                    #getList(list(corrected_data_top.keys()), val[1])
                    top_countries = top_countries + 1
                    enrolement_top = enrolement_top + int(val[2])
                else:
                    enrolement_low = enrolement_low + int(val[2])
                    low_countries = low_countries + 1


        enrolement_top = enrolement_top * (1/top_countries)
        enrolement_low = enrolement_low * (1 / low_countries)
        years_list[i] = [enrolement_top, enrolement_low]
        enrolement_top = 0
        enrolement_low = 0
        top_countries = 0
        low_countries = 0



    keys = list(years_list.keys())
    values_top = []
    values_low = []
    for arr in years_list.values():
        values_top.append(arr[0])
        values_low.append(arr[1])

    print(values_top)
    print(values_low)
    print(np.corrcoef(values_top, values_low))

    fig, ax = plt.subplots(figsize=(10, 6))
    # Plot original data
    plt.plot(keys, values_top, color='red', label="Average enrollment for Universities ranked higher than 50")
    plt.plot(keys, values_low, color='skyblue', label="Average enrollment for Universities ranked lower than 50")

    # Regression for values_top
    coeffs_top = np.polyfit(keys, values_top, 1)  # Linear fit (degree=1)
    regression_line_top = np.poly1d(coeffs_top)  # Regression equation
    plt.plot(keys, regression_line_top(keys), color='darkred', linestyle='--', label='Regression Line (Top)')

    # Regression for values_low
    coeffs_low = np.polyfit(keys, values_low, 1)  # Linear fit (degree=1)
    regression_line_low = np.poly1d(coeffs_low)  # Regression equation
    plt.plot(keys, regression_line_low(keys), color='blue', linestyle='--', label='Regression Line (Low)')

    # Add legend and ticks
    plt.legend()
    plt.xticks(np.arange(2003, 2023, 1))
    plt.xlabel('Year')
    plt.ylabel('Average Gross Enrollment in %')
    plt.title('Average Enrollment Over Years')
    plt.grid(True)
    plt.show()












def getList(lst, search):
    for element in lst:
        if search == element:
            print(element)

















def main():
    top_universities()


if __name__ == "__main__":
    main()