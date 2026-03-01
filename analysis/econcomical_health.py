import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections
import numpy as np
import matplotlib.ticker as ticker

import psycopg2
from anaconda_navigator.api.external_apps.validation_utils import is_int
from matplotlib.lines import lineStyles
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
        elif get_close_matches(key.lower(), ["United Kingdom"], n=1, cutoff=0.7):
            corrected_data_top["United Kingdom of Great Britain and Northern Ireland"] = corrected_data_top.get("United Kingdom of Great Britain and Northern Ireland", 0) + value
        else:
            corrected_data_top[key] = value

    # ----------------------------------------------------------
    print(corrected_data_top)







    #----------------------------------------------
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

    #----------------------------------------------------------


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
    query3 =  """
                    SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator FROM "OECD"
                    WHERE "OECD".indicator = 'Unemployment rate'
                    AND "OECD".subject = 'Total'
                    AND "OECD".frequency = 'Annual';
               """
    query4 = """
                    SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator FROM "OECD"
                    WHERE "OECD".indicator = 'Inflation (CPI)'
                    AND "OECD".subject = 'Total'
                    AND "OECD".measure = 'Annual growth rate (%)'
                    AND "OECD".frequency = 'Annual';
                """
    query5 = """
                    
                    SELECT  unesco.Time, unesco.country, unesco.value, unesco.Indicator  FROM unesco
                    WHERE indicator = 'GDP (current US$)';
                """

    cursor.execute(query)
    result = cursor.fetchall()
    funding_top = 0
    funding_low = 0
    top_countries = 0
    low_countries = 0
    years_list = {}
    for i in range(1970,2021,5):
        years_list[i] = 0
        for val in result:
            if int(val[0]) == i and val[2] is not None:

                if get_close_matches(val[1], corrected_data_top.keys(), n=1, cutoff=0.7):

                    #getList(list(corrected_data_top.keys()), val[1])
                    if int(val[2])>100000:
                        print("High value: ", val[2])
                        print("High value country: ", val[1])

                    top_countries = top_countries + 1
                    funding_top = funding_top + int(val[2])
                else:
                    if int(val[2])>100000:
                        print("High value: ", val[2])
                        print("High value country: ", val[1])
                        funding_low = funding_low + (int(val[2])*(1/(10**9)))
                        #print("low country: ", val[1])
                        low_countries = low_countries + 1
                        print("High value: ", (int(val[2])*(1/(10**9))))
                        print("High value country: ", val[1])
                    else:
                        funding_low = funding_low + int(val[2])
                        # print("low country: ", val[1])
                        low_countries = low_countries + 1

        if(top_countries !=0):
            funding_top = funding_top * (1/top_countries)
        if (low_countries != 0):
            funding_low = funding_low * (1 / low_countries)
        years_list[i] = [funding_top, funding_low]
        funding_top = 0
        funding_low = 0

        top_countries = 0
        low_countries = 0

#-----------------------------------------------------------------------------
    #Unemployment rate
    cursor.execute(query3)
    result = cursor.fetchall()
    unemployment_top = 0
    unemployment_low = 0
    top_countries = 0
    low_countries = 0
    years_list_unemployment = {}
    for i in range(1970, 2021, 5):
        years_list_unemployment[i] = 0
        for val in result:
            if int(val[1]) == i and val[2] is not None:
                if get_close_matches(val[0], ['European Union', 'OECD', 'Euro area (19 countries)'], n=1, cutoff=0.7):
                    continue
                if(val[0]== 'United Kingdom'):

                    top_countries = top_countries + 1
                    unemployment_top = unemployment_top + float(val[2])
                if get_close_matches(val[0], corrected_data_top.keys(), n=1, cutoff=0.7):

                    top_countries = top_countries + 1
                    unemployment_top = unemployment_top + float(val[2])
                else:
                        unemployment_low = unemployment_low + float(val[2])
                        # print("low country: ", val[1])
                        low_countries = low_countries + 1

        if (top_countries != 0):
            unemployment_top = unemployment_top * (1 / top_countries)
        if (low_countries != 0):
            unemployment_low = unemployment_low * (1 / low_countries)
        years_list_unemployment[i] = [unemployment_top, unemployment_low]
        unemployment_top = 0
        unemployment_low = 0

        top_countries = 0
        low_countries = 0
    print(years_list_unemployment)


#-----------------------------------------------
    # Inflation
    cursor.execute(query4)
    result = cursor.fetchall()
    inflation_top = 0
    inflation_low = 0
    top_countries = 0
    low_countries = 0
    years_list_inflation = {}
    for i in range(1970, 2021, 5):
        years_list_inflation[i] = 0
        for val in result:
            if int(val[1]) == i and val[2] is not None:
                if get_close_matches(val[0], ['European Union', 'OECD', 'Euro area (19 countries)'], n=1, cutoff=0.7):
                    continue
                if (val[0] == 'United Kingdom'):
                    top_countries = top_countries + 1
                    inflation_top = inflation_top + float(val[2])
                if get_close_matches(val[0], corrected_data_top.keys(), n=1, cutoff=0.7):

                    top_countries = top_countries + 1
                    inflation_top = inflation_top + float(val[2])
                else:
                    inflation_low = inflation_low + float(val[2])
                    # print("low country: ", val[1])
                    low_countries = low_countries + 1

        if (top_countries != 0):
            inflation_top = inflation_top * (1 / top_countries)
        if (low_countries != 0):
            inflation_low = inflation_low * (1 / low_countries)
        years_list_inflation[i] = [inflation_top, inflation_low]
        inflation_top = 0
        inflation_low = 0

        top_countries = 0
        low_countries = 0
    print('inflation', years_list_inflation)

#-----------------------------------------------
    # GDP in US dollar
    cursor.execute(query5)
    result = cursor.fetchall()
    gdp_top = 0
    gdp_low = 0
    top_countries = 0
    low_countries = 0
    years_list_gdp = {}
    for i in range(1970, 2021, 5):
        years_list_gdp[i] = 0
        for val in result:
            if int(val[0]) == i and val[2] is not None:

                if get_close_matches(val[1], corrected_data_top.keys(), n=1, cutoff=0.7):

                    # getList(list(corrected_data_top.keys()), val[1])


                    top_countries = top_countries + 1
                    gdp_top = gdp_top + int(val[2])
                else:
                    gdp_low = gdp_low + int(val[2])
                    # print("low country: ", val[1])
                    low_countries = low_countries + 1

        if (top_countries != 0):
            gdp_top = gdp_top * (1 / top_countries)
            gdp_top = gdp_top * (1 / (10**6))

        if (low_countries != 0):
            gdp_low = gdp_low * (1 / low_countries)
            gdp_low = gdp_low * (1 / (10 ** 6))
        years_list_gdp[i] = [gdp_top, gdp_low]
        gdp_top = 0
        gdp_low = 0

        top_countries = 0
        low_countries = 0
    print("GDP: ",years_list_gdp)


#-------------------------------



















    keys = list(years_list.keys())
    values_top = []
    values_low = []

    for arr in years_list.values():
        values_top.append(int(arr[0]))
        values_low.append(int(arr[1]))

    #print((values_top))
    #print((values_low))


    plt.plot(keys, values_top, color='red', label = "Average Government expenditure on tertiary education for countries ranked higher then 50")
    plt.plot(keys, values_low, color='skyblue', label="Average Government expenditure on tertiary education for countries ranked lower then 50")

    values_top = []
    values_low = []

    for arr in years_list_gdp.values():
        values_top.append(int(arr[0]))
        values_low.append(int(arr[1]))

    plt.plot(keys, values_top, color='red', linestyle='dashed',
             label="Average GDP in US Dollar rate for countries ranked higher then 50")

    plt.plot(keys, values_low, color='skyblue', linestyle='dashed',
             label="Average GDP in US Dollar for countries ranked lower then 50")



    #for arr in years_list_gdp.values():
    #    values_top.append(int(arr[0]))
    #    values_low.append(int(arr[1]))
    values_top = []
    values_low = []
    for arr in years_list_unemployment.values():
        values_top.append(int(arr[0]))
        values_low.append(int(arr[1]))
    '''
    
    plt.plot(keys, values_top, color='red',linestyle= 'dashed',
             label="Average unemployment rate for countries ranked higher then 50")

    plt.plot(keys, values_low, color='skyblue', linestyle= 'dashed',
            label="Average unemployment rate for countries ranked lower then 50")
    '''
    values_top = []
    values_low = []
    for arr in years_list_inflation.values():
        values_top.append(int(arr[0]))
        values_low.append(int(arr[1]))
    '''
    
    

    plt.plot(keys, values_top, color='red', linestyle='dotted',
             label="Average annual growth inflation for countries ranked higher then 50")

    plt.plot(keys, values_low, color='skyblue', linestyle='dotted',
             label="Average annual growth inflation for countries ranked lower then 50")
    '''
    # Add labels, title, and legend
    plt.xlabel('Years')
    #plt.ylabel('US$ (millions) for Government Expenditure \n Percentage in labour force for unemployment rate'
    #           '\n Inflation growth rate in percentage(log-scaled)')
    plt.ylabel('GDP in US$ (millions)')

    #plt.title('Average Government expenditure on tertiary education compared to Unemployment and Inflation')
    plt.title('Average Government expenditure on tertiary education compared to GDP')
    plt.yscale('log')
    plt.xticks(ticks= keys,labels=keys)
    #plt.ylim(0, 6269976)  # Change the range as needed
    plt.legend()
    print((10 ** 6))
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