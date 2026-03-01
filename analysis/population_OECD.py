import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections
import numpy as np
import matplotlib.ticker as ticker

import psycopg2
from anaconda_navigator.api.external_apps.validation_utils import is_int
from numba.core.cgutils import ifnot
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
                    if (int(r[4]) <= 50):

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
    # print(counter)
    # Correct the keys
    corrected_data_top = {}

    for key, value in countries_count_top.items():
        if get_close_matches(key.lower(), ["united states"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity
            # print("key", key, "value", value)
            corrected_data_top["United States of America"] = corrected_data_top.get("United States of America",
                                                                                    0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["china"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity
            # print("key", key, "value", value)
            corrected_data_top["China"] = corrected_data_top.get("China", 0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["United Kingdom"], n=1, cutoff=0.7):
            corrected_data_top["United Kingdom of Great Britain and Northern Ireland"] = corrected_data_top.get(
                "United Kingdom of Great Britain and Northern Ireland", 0) + value
        else:
            corrected_data_top[key] = value

    # ----------------------------------------------------------
    print(corrected_data_top)

    # ----------------------------------------------
    corrected_data_low = {}
    for key, value in countries_count_low.items():
        if get_close_matches(key.lower(), ["united states"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity
            # print("key", key, "value", value)
            corrected_data_low["United States of America"] = corrected_data_low.get("United States of America",
                                                                                    0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["china"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity
            # print("key", key, "value", value)
            corrected_data_low["China"] = corrected_data_low.get("China", 0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["United Kingdom"], n=1, cutoff=0.7):
            corrected_data_low["United Kingdom of Great Britain and Northern Ireland"] = corrected_data_low.get(
                "United Kingdom of Great Britain and Northern Ireland", 0) + value
        else:
            corrected_data_low[key] = value

    # ----------------------------------------------------------

    # Remove top universities in low-list
    for key in corrected_data_top.keys():
        if key in corrected_data_low:
            corrected_data_low.pop(key)
    cursor = connection.cursor()

    query = """
                   SELECT unesco.Time, unesco.country, unesco.value, unesco.Indicator
                   FROM unesco
                   WHERE indicator = 'Government expenditure on tertiary education, US$ (millions)';
               """
    query3 = """
                    SELECT country,time_period, "OBS_VALUE" FROM "OECD"
                    WHERE "OECD".indicator = 'Population'
                    AND "OECD".subject = 'Total';
               """


    cursor.execute(query)
    result = cursor.fetchall()
    funding_top = 0
    funding_low = 0
    top_countries = 0
    low_countries = 0
    years_list = {}
    for i in range(1970, 2021, 5):
        years_list[i] = 0
        for val in result:
            if int(val[0]) == i and val[2] is not None:

                if get_close_matches(val[1], corrected_data_top.keys(), n=1, cutoff=0.7):

                    # getList(list(corrected_data_top.keys()), val[1])
                    if int(val[2]) > 100000:
                        print("High value: ", val[2])
                        print("High value country: ", val[1])

                    top_countries = top_countries + 1
                    funding_top = funding_top + int(val[2])
                else:
                    if int(val[2]) > 100000:
                        print("High value: ", val[2])
                        print("High value country: ", val[1])
                        funding_low = funding_low + (int(val[2]) * (1 / (10 ** 9)))
                        # print("low country: ", val[1])
                        low_countries = low_countries + 1
                        print("High value: ", (int(val[2]) * (1 / (10 ** 9))))
                        print("High value country: ", val[1])
                    else:
                        funding_low = funding_low + int(val[2])
                        # print("low country: ", val[1])
                        low_countries = low_countries + 1

        if (top_countries != 0):
            funding_top = funding_top * (1 / top_countries)
        if (low_countries != 0):
            funding_low = funding_low * (1 / low_countries)
        years_list[i] = [funding_top, funding_low]
        funding_top = 0
        funding_low = 0

        top_countries = 0
        low_countries = 0

    # -----------------------------------------------------------------------------


    # -----------------------------------------------
    # Inflation
    cursor.execute(query3)
    result = cursor.fetchall()
    population_top = 0
    population_low = 0
    top_countries = 0
    low_countries = 0
    years_list_population = {}
    for i in range(1970, 2021, 1):
        years_list_population[i] = 0
        for val in result:
            if int(val[1]) == i and val[2] is not None:
                if get_close_matches(val[0], ['European Union', 'OECD', 'Euro area (19 countries)'], n=1, cutoff=0.7):
                    continue
                elif (val[0] == 'United Kingdom'):
                    top_countries = top_countries + 1
                    population_top = population_top + float(val[2])
                elif (val[0] == 'United States'):
                    top_countries = top_countries + 1
                    population_top = population_top + float(val[2])
                elif (val[0] == "China (People's Republic of)"):
                    top_countries = top_countries + 1
                    population_top = population_top + float(val[2])
                    print(val[0])
                elif get_close_matches(val[0], corrected_data_top.keys(), n=1, cutoff=0.7):

                    top_countries = top_countries + 1
                    population_top = population_top + float(val[2])
                else:
                    population_low = population_low + float(val[2])
                    # print("low country: ", val[1])
                    low_countries = low_countries + 1

        if (top_countries != 0):
            population_top = population_top * (1 / top_countries)
        if (low_countries != 0):
            population_low = population_low * (1 / low_countries)
        years_list_population[i] = [population_top, population_low]
        population_top = 0
        population_low = 0

        top_countries = 0
        low_countries = 0
    print('population in million', years_list_population)

    # -----------------------------------------------


    keys = list(years_list.keys())
    values_top = []
    values_low = []
    for arr in years_list.values():
        values_top.append(int(arr[0]))
        values_low.append(int(arr[1]))

    # print((values_top))
    # print((values_low))

    plt.plot(keys, values_top, color='red',
             label="Average Government expenditure on tertiary education for countries with Universities ranked higher then 50")
    plt.plot(keys, values_low, color='skyblue',
             label="Average Government expenditure on tertiary education for countries with Universities ranked lower then 50")
    # Add labels, title, and legend
    plt.xlabel('Years')
    plt.ylabel('US$ (millions) (log-scaled)')
    plt.title('Average Government expenditure on tertiary education')
    plt.yscale('log')
    plt.xticks(ticks=keys, labels=keys)
    # plt.ylim(0, 6269976)  # Change the range as needed
    plt.legend()

    # Show the graph
    plt.show()


def getList(lst, search):
    for element in lst:
        if search == element:
            print(element)


def main():
    top_universities()


if __name__ == "__main__":
    main()