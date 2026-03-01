import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from difflib import get_close_matches
import collections

import psycopg2
from anaconda_navigator.api.external_apps.validation_utils import is_int
from numba.cuda.printimpl import print_item
from sipbuild.generator.parser.annotations import string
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
                SELECT * FROM "additional_information_theWorldUniversities";
            """

        cursor.execute(query)
        result = cursor.fetchall()
        counter = 0

        for r in result:
            counter = counter + 1

            if r[9] is not None:
                s = r[9]
                s = s.replace("=", "")
                if s.isdigit():

                    if (int(s) <= 50):

                        if r[19] in countries_count_top.keys():
                            countries_count_top[r[19]] = countries_count_top[r[19]] + 1
                        else:
                            countries_count_top[r[19]] = 1
                    else:
                        if r[19] in countries_count_low.keys():
                            countries_count_low[r[19]] = countries_count_low[r[19]] + 1
                        else:
                            countries_count_low[r[19]] = 1
                else:
                    if r[19] in countries_count_low.keys():
                        countries_count_low[r[19]] = countries_count_low[r[19]] + 1
                    else:
                        countries_count_low[r[19]] = 1
            else:
                if r[19] in countries_count_low.keys():
                    countries_count_low[r[19]] = countries_count_low[r[19]] + 1
                else:
                    countries_count_low[r[19]] = 1

    except Exception as e:
        print("Error while connecting to PostgreSQL:", e)

    finally:
        # Close the connection
        if connection:
            cursor.close()
            connection.close()
            #print("PostgreSQL connection closed")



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

    # Plotting the histogram
    plt.figure(figsize=(10, 6))
    plt.xlabel("Countries")
    plt.ylabel("Number of times ranked over 2003-2023")
    plt.title("Histogram of top 50 ranked universities")
    plt.bar(keys[0:10], values[0:10], color='skyblue')



    world = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
    #print(corrected_data_top)
    data = {
        "Country": corrected_data_top.keys(),
        "Value": corrected_data_top.values()
    }
    df = pd.DataFrame(data)

    # Merge your data with the world shape data
    merged = world.merge(df, how="left", left_on="name", right_on="Country")

    # Plot the map
    fig, ax = plt.subplots(1, 1, figsize=(15, 10))

    world.plot(ax=ax, color="skyblue", edgecolor='black')

    # Plot bubbles
    merged.dropna(subset=["Value"]).apply(
        lambda row: ax.scatter(
            row.geometry.centroid.x,  # Offset x position slightly
            row.geometry.centroid.y,  # Offset y position slightly
            s=row["Value"]*5,
            color="red",
            alpha=0.6,
            edgecolor="k"

        ),
        axis=1
    )

    # Add labels
    european_countries = [
        "Albania", "Andorra", "Armenia", "Austria", "Azerbaijan", "Belarus",
        "Belgium", "Bosnia and Herzegovina", "Bulgaria", "Croatia", "Cyprus",
        "Czech Republic", "Denmark", "Estonia", "Finland", "France", "Georgia",
        "Germany", "Greece", "Hungary", "Iceland", "Ireland", "Italy",
        "Kazakhstan", "Kosovo", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg",
        "Malta", "Moldova", "Monaco", "Montenegro", "Netherlands", "North Macedonia",
        "Norway", "Poland", "Portugal", "Romania", "San Marino", "Serbia",
        "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey",
        "Ukraine", "Vatican City"
    ]

    for i, row in merged.iterrows():
        if not pd.isna(row["Value"]):
            if not row["name"] in european_countries:
                ax.text(row.geometry.centroid.x + 1, row.geometry.centroid.y + 1, row["name"],
                        fontsize=7, ha="center", color="blue")

    # Add a legend for bubble sizes
    handles = [
        plt.scatter([], [], s=100, alpha=0.6, color="red", edgecolor="k", label="Small Value"),
        plt.scatter([], [], s=200, alpha=0.6, color="red", edgecolor="k", label="Small to medium Value"),
        plt.scatter([], [], s=300, alpha=0.6, color="red", edgecolor="k", label="Medium Value"),
        plt.scatter([], [], s=400, alpha=0.6, color="red", edgecolor="k", label="Large Value"),
    ]
    ax.legend(handles=handles, title="Value Legend", loc="lower left", fontsize=8, title_fontsize=10)

    # Add title
    plt.title("Global Bubble Map of top 50 ranked universities")
    plt.show()





    #----------------------------------------------
    corrected_data_low = {}
    for key, value in countries_count_low.items():
        if get_close_matches(key.lower(), ["united states"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity

            corrected_data_low["United States of America"] = corrected_data_low.get("United States of America", 0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["china"], n=1, cutoff=0.7):  # Adjust cutoff for sensitivity

            corrected_data_low["China"] = corrected_data_low.get("China", 0) + value  # Aggregate values
        elif get_close_matches(key.lower(), ["Russian Federation"], n=1, cutoff=0.7):
            corrected_data_low["Russia"] = corrected_data_low.get("Russia", 0) + value  # Aggregate values

        else:

            corrected_data_low[key] = value

    #----------------------------------------------------------
    world = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
    #print(corrected_data_low)
    #Remove top universities in low-list
    for key in corrected_data_top.keys():
        if key in corrected_data_low:
            corrected_data_low.pop(key)

    print(corrected_data_low)
    data = {
        "Country": corrected_data_low.keys(),
        "Value": corrected_data_low.values()
    }
    df = pd.DataFrame(data)

    # Merge your data with the world shape data
    merged = world.merge(df, how="left", left_on="name", right_on="Country")

    # Plot the map
    fig, ax = plt.subplots(1, 1, figsize=(15, 10))
    world.plot(ax=ax, color="lightgrey",edgecolor='black')
    plt.title("Global Bubble Map of below 50 ranked universities")
    # Plot bubbles
    merged.dropna(subset=["Value"]).apply(
        lambda row: ax.scatter(
            row.geometry.centroid.x,  # Offset x position slightly
            row.geometry.centroid.y,  # Offset y position slightly
            s=row["Value"],
            color="red",
            alpha=0.6,
            edgecolor="k"

        ),
        axis=1
    )

    # Add labels
    european_countries = [
        "Albania", "Andorra", "Armenia", "Austria", "Azerbaijan", "Belarus",
        "Belgium", "Bosnia and Herzegovina", "Bulgaria", "Croatia", "Cyprus",
        "Czech Republic", "Denmark", "Estonia", "Finland", "Georgia",
        "Germany", "Greece", "Hungary", "Iceland", "Ireland", "Italy",
        "Kazakhstan", "Kosovo", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg",
        "Malta", "Moldova", "Monaco", "Montenegro", "Netherlands", "North Macedonia",
        "Norway", "Poland", "Portugal", "Romania", "San Marino", "Serbia",
        "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey",
        "Ukraine", "Vatican City"
    ]

    for i, row in merged.iterrows():
        if not pd.isna(row["Value"]):
            if not row["name"] in european_countries:
                ax.text(row.geometry.centroid.x+1, row.geometry.centroid.y+1, row["name"],
                        fontsize=7, ha="center", color="blue")



    print(corrected_data_top)
    sorted_data = sorted(corrected_data_low.items(), key=lambda kv: kv[1], reverse=True)
    sorted_data = collections.OrderedDict(sorted_data)

    # Separate keys and values for plotting
    keys = list(sorted_data.keys())

    values = list(sorted_data.values())
    # Add a legend for bubble sizes
    handles = [
        plt.scatter([], [], s=100, alpha=0.6, color="red", edgecolor="k", label="Small Value"),
        plt.scatter([], [], s=200, alpha=0.6, color="red", edgecolor="k", label="Small to medium Value"),
        plt.scatter([], [], s=300, alpha=0.6, color="red", edgecolor="k", label="Medium Value"),
        plt.scatter([], [], s=400, alpha=0.6, color="red", edgecolor="k", label="Large Value"),
    ]
    ax.legend(handles=handles, title="Value Legend", loc="lower left", fontsize=8, title_fontsize=10)

    # Plotting the histogram
    plt.figure(figsize=(10, 6))
    plt.bar(keys[0:10], values[0:10], color='skyblue')
    plt.xlabel("Countries")
    plt.ylabel("Number of times ranked over 2003-2023")
    plt.title("Histogram of below 50 ranked universities")
    plt.show()

















def main():
    top_universities()


if __name__ == "__main__":
    main()