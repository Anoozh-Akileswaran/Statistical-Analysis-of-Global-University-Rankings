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

query7SATGRAD = '''
    WITH ranked_colleges AS (
        SELECT
            "INSTNM",
            (AVG(CAST("SATWRMID" AS FLOAT)) + AVG(CAST("SATVRMID" AS FLOAT)) + AVG(CAST("SATMTMID" AS FLOAT))) AS avg_overall_score,
            AVG(CAST("C200_4" AS FLOAT)) AS avg_graduation_rate,
            CASE
                WHEN "INSTNM" IN (
                    'Harvard University',
                    'Yale University',
                    'Princeton University',
                    'Columbia University in the City of New York',
                    'Dartmouth College',
                    'University of Pennsylvania',
                    'Brown University',
                    'Cornell University'
                ) THEN 'Ivy League'
                ELSE 'Other'
            END AS college_type
        FROM merged1
        WHERE "Start_YEAR" > 1919
          AND "SATWRMID" IS NOT NULL
          AND "SATVRMID" IS NOT NULL
          AND "SATMTMID" IS NOT NULL
          AND "C200_4" IS NOT NULL
        GROUP BY "INSTNM"
    )
    SELECT
        RANK() OVER (ORDER BY avg_overall_score DESC) AS rank,
        "INSTNM",
        avg_overall_score,
        avg_graduation_rate,
        college_type
    FROM ranked_colleges
    ORDER BY rank;
'''

cursor.execute(query7SATGRAD)

results7SATGRAD = []
dfresults7SATGRAD = pd.DataFrame(columns=['rank', 'INSTNM','avg_overall_score', 'avg_graduation_rate', 'college_type'])

for i,data in enumerate(cursor):
    results7SATGRAD.append(data)

result7SATGRADRank, result7SATGRADINSTNM, result7SATGRADScore, result7SATGRADrate,result7SATGRADtype = zip(*results7SATGRAD)

for i in range(len(result7SATGRADINSTNM)):
    dfresults7SATGRAD.loc[i] = [result7SATGRADRank[i], result7SATGRADINSTNM[i], result7SATGRADScore[i], result7SATGRADrate[i], result7SATGRADtype[i]]

plt.figure(figsize=(10, 6))
dfresults7SATGRAD['color'] = np.where(dfresults7SATGRAD['college_type'] == 'Ivy League', 'gold', 'blue')

sns.scatterplot(x='avg_overall_score', y='avg_graduation_rate', data=dfresults7SATGRAD, hue='color', palette={'gold': 'gold', 'blue': 'blue'}, s=100)

X = dfresults7SATGRAD['avg_overall_score']
y = dfresults7SATGRAD['avg_graduation_rate']

X = sm.add_constant(X)
model = sm.OLS(y, X).fit()

predictions = model.predict(X)

plt.plot(dfresults7SATGRAD['avg_overall_score'], predictions, color='red', linewidth=2, label='Regression Line')

plt.title('SAT Scores vs Graduation Rate', fontsize=14)
plt.xlabel('Average SAT Score', fontsize=12)
plt.ylabel('Average Graduation Rate', fontsize=12)
legend_elements = [
    Line2D([0], [0], marker='o', color='w', markerfacecolor='gold', markersize=10, label='Ivy League'),
    Line2D([0], [0], marker='o', color='w', markerfacecolor='blue', markersize=10, label='Other')
]

plt.legend(handles=legend_elements, title="College Type", loc="upper left")

plt.tight_layout()
plt.show()

query7RankingvsGRAD = '''
    SELECT 
    CASE 
    WHEN name = '"University of California, Berkeley"' THEN 'University of California-Berkeley'
    WHEN name = 'The University of Chicago' THEN 'University of Chicago'
    ELSE name
    END AS corrected_name,
    AVG(CAST("C200_4" AS FLOAT)) AS avg_grad,
    AVG(CAST(CASE WHEN POSITION('–' IN scores_overall) > 0 THEN SUBSTRING(scores_overall FROM 1 FOR POSITION('–' IN scores_overall) - 1) ELSE scores_overall END AS FLOAT)) AS avg_scores_overall
    FROM scores, merged1
    WHERE scores.name = merged1."INSTNM" AND
          "C200_4" IS NOT NULL AND
          scores_overall IS NOT NULL AND
          scores_overall != '' AND
          scores.time = 2024
    GROUP BY name
    ORDER BY avg_scores_overall DESC;
'''

cursor.execute(query7RankingvsGRAD)

results7RankingvsGRAD = []
dfresults7RankingvsGRAD = pd.DataFrame(columns=['name', 'avg_grad','avg_overall_score'])

for i,data in enumerate(cursor):
    results7RankingvsGRAD.append(data)

result7RankingvsGRADname, result7RankingvsGRADgrad, result7RankingvsGRADScore = zip(*results7RankingvsGRAD)
print(result7RankingvsGRADname)
print(len(result7RankingvsGRADname))
for i in range(len(result7RankingvsGRADname)):
    dfresults7RankingvsGRAD.loc[i] = [result7RankingvsGRADname[i], result7RankingvsGRADgrad[i], result7RankingvsGRADScore[i]]

plt.figure(figsize=(10, 6))

sns.scatterplot(data=dfresults7RankingvsGRAD, x='avg_overall_score', y='avg_grad', color='blue', s=100, edgecolor='black')

sns.regplot(data=dfresults7RankingvsGRAD, x='avg_overall_score', y='avg_grad', scatter=False, color='blue', line_kws={'color': 'red', 'linewidth': 2})

plt.xlabel('Ranking Score', fontsize=12)
plt.ylabel('Average Graduation Rate', fontsize=12)
plt.title('Ranking Score vs Graduation Rate', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.show()


cursor.close()
connection.close()