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

query8COSTvsSCORE = '''
    SELECT "INSTNM", AVG(CAST("COSTT4_A" AS FLOAT)) AS cost,
       AVG(CAST(CASE WHEN POSITION('–' IN scores_overall) > 0 THEN SUBSTRING(scores_overall FROM 1 FOR POSITION('–' IN scores_overall) - 1) ELSE scores_overall END AS FLOAT)) AS avg_scores_overall
    FROM merged1, scores
    WHERE "Start_YEAR" = 2022 AND "COSTT4_A" IS NOT NULL AND scores.time =2022 AND ("INSTNM" = scores.name) AND
              scores_overall IS NOT NULL AND scores_overall != ''
    GROUP BY "INSTNM"
    ORDER BY cost DESC;
'''

cursor.execute(query8COSTvsSCORE)

results8COSTvsSCORE = []

for i,data in enumerate(cursor):
    results8COSTvsSCORE.append(data)
    #print(data)

COSTvsSCOREregion, COSTvsSCOREcost, COSTvsSCOREscore = zip(*results8COSTvsSCORE)

df8COSTvsSCORE = pd.DataFrame(columns=['region','cost', 'score'])

for i in range(len(COSTvsSCOREregion)):
    df8COSTvsSCORE.loc[i] = [COSTvsSCOREregion[i], COSTvsSCOREcost[i], COSTvsSCOREscore[i]]

print(df8COSTvsSCORE)

plt.figure(figsize=(10, 6))

# Plotting the scatter plot
sns.scatterplot(data=df8COSTvsSCORE, x='score', y='cost', color='blue', s=100, edgecolor='black')

# Adding a regression line using seaborn's regplot (with scatter)
sns.regplot(data=df8COSTvsSCORE, x='score', y='cost', scatter=False, color='blue', line_kws={'color': 'red', 'linewidth': 2})

# Set labels and title
plt.xlabel('Ranking Score', fontsize=12)
plt.ylabel('Avg cost of attendance', fontsize=12)
plt.title('Ranking Score vs Avg cost of attendance', fontsize=14, fontweight='bold')

# Show the plot
plt.tight_layout()
plt.show()
plt.close()

cursor.close()
connection.close()
