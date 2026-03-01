import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os
import statsmodels.api as sm
import geopandas as gpd
import fiona
from matplotlib.lines import Line2D

import geopandas as gpd


connection = psycopg2.connect(database='postgres', user="demo2", password='mysecretpassword', host="localhost", port=54321)

cursor = connection.cursor()

query11collab = '''
    WITH ranked_colleges AS (
        SELECT
            universities.region,
            scoretable.name AS college_name,
            CAST(scoretable.score AS FLOAT) AS score,
            ROW_NUMBER() OVER (
                PARTITION BY universities.region
                ORDER BY CAST(scoretable.score AS FLOAT) DESC
            ) AS rank
        FROM scoretable
        JOIN universities ON scoretable.name = universities.name
        WHERE scoretable.time = 2024
          AND score IS NOT NULL
    ), top3_colleges AS (
        SELECT
            region,
            score
        FROM ranked_colleges
        WHERE rank <= 3
    ), avg_scores AS (
        SELECT
            CASE
                WHEN region IN ('United_States', 'Ulnited_States', 'UNITED_STATES') THEN 'United States'
                WHEN region IN ('ChiXa', 'Chin', 'Chia', 'CHINA') THEN 'China'
                ELSE region
            END AS standardized_region,
            AVG(score) AS avg_top3_score
        FROM top3_colleges
        GROUP BY standardized_region
    )
    SELECT
        avg_scores.standardized_region,
        avg_scores.avg_top3_score,
        gii."2022" AS collaboration
    FROM avg_scores
    LEFT JOIN public.globalinnovationindex gii
    ON avg_scores.standardized_region = gii."Economy Name"
    WHERE gii."Indicator ID" = 'WIPO.GII.118'
      AND gii."Attribute 1" = 'Score';
'''

cursor.execute(query11collab)

results11collab = []

for i,data in enumerate(cursor):
    results11collab.append(data)
    #print(data)

collabregion, collabstop3core, collabrate = zip(*results11collab)

df11collab = pd.DataFrame(columns=['region', 'score', 'collaboration'])

for i in range(len(collabregion)):
    df11collab.loc[i] = [collabregion[i], collabstop3core[i], collabrate[i]]

print(df11collab)

plt.figure(figsize=(10, 6))

# Plotting the scatter plot
sns.scatterplot(data=df11collab, x='score', y='collaboration', color='blue', s=100, edgecolor='black')

# Adding a regression line using seaborn's regplot (with scatter)
sns.regplot(data=df11collab, x='score', y='collaboration', scatter=False, color='blue', line_kws={'color': 'red', 'linewidth': 2})

# Set labels and title
plt.xlabel('Avg Ranking Score (Top 3)', fontsize=12)
plt.ylabel('Collaboration Score', fontsize=12)
plt.title('Avg Ranking Score (Top 3) vs Collaboration Score', fontsize=14, fontweight='bold')

# Show the plot

plt.tight_layout()
plt.show()
plt.close()

cursor.close()
connection.close()