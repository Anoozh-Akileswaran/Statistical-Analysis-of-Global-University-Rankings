import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os

connection = psycopg2.connect(database='postgres', user="demo2", password='mysecretpassword', host="localhost", port=54321)

cursor = connection.cursor()

query10 = """
    WITH top_50 AS (SELECT name,
                       time,
                       CASE
                           WHEN indicator_pcp IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pcp AS FLOAT) END            AS indicator_pcp,
                       CASE
                           WHEN indicator_award IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_award AS FLOAT) END          AS indicator_award,
                       CASE
                           WHEN indicator_hici IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_hici AS FLOAT) END           AS indicator_hici,
                       CASE
                           WHEN indicator_pub IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pub AS FLOAT) END            AS indicator_pub,
                       CASE
                           WHEN indicator_ns IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_ns AS FLOAT) END             AS indicator_ns,
                       CASE
                           WHEN indicator_alumni IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_alumni AS FLOAT) END         AS indicator_alumni,
                       CASE WHEN region IN ('United_States', 'Ulnited_States') THEN 'United States' WHEN region IN ('ChiXa', 'Chin', 'Chia') THEN 'China' ELSE region END AS region,
                       (CASE
                            WHEN indicator_pcp IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                        CASE
                            WHEN indicator_award IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_hici IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_pub IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_ns IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_alumni IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_alumni AS FLOAT) END * 0.1) AS weighted_score
                FROM academic_ranking
                WHERE time = 2024
                  AND (
                    (CASE
                         WHEN indicator_pcp IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                     CASE
                         WHEN indicator_award IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_hici IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_pub IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_ns IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_alumni IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_alumni AS FLOAT) END * 0.1
                        ) IS NOT NULL
                    )
                ORDER BY weighted_score DESC
                LIMIT 50
)
SELECT region,COUNT(region) AS count
FROM top_50
GROUP BY region
ORDER BY count DESC;
"""

query10mid = """
    WITH top_50 AS (SELECT name,
                       time,
                       CASE
                           WHEN indicator_pcp IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pcp AS FLOAT) END            AS indicator_pcp,
                       CASE
                           WHEN indicator_award IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_award AS FLOAT) END          AS indicator_award,
                       CASE
                           WHEN indicator_hici IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_hici AS FLOAT) END           AS indicator_hici,
                       CASE
                           WHEN indicator_pub IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pub AS FLOAT) END            AS indicator_pub,
                       CASE
                           WHEN indicator_ns IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_ns AS FLOAT) END             AS indicator_ns,
                       CASE
                           WHEN indicator_alumni IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_alumni AS FLOAT) END         AS indicator_alumni,
                       CASE WHEN region IN ('United_States', 'Ulnited_States') THEN 'United States' WHEN region IN ('ChiXa', 'Chin', 'Chia') THEN 'China' ELSE region END AS region,
                       (CASE
                            WHEN indicator_pcp IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                        CASE
                            WHEN indicator_award IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_hici IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_pub IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_ns IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_alumni IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_alumni AS FLOAT) END * 0.1) AS weighted_score
                FROM academic_ranking
                WHERE time = 2024
                  AND (
                    (CASE
                         WHEN indicator_pcp IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                     CASE
                         WHEN indicator_award IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_hici IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_pub IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_ns IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_alumni IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_alumni AS FLOAT) END * 0.1
                        ) IS NOT NULL
                    )
                ORDER BY weighted_score DESC
                LIMIT 50 OFFSET 50
)
SELECT region,COUNT(region) AS count
FROM top_50
GROUP BY region
ORDER BY count DESC;
"""

query10last50 = """
    WITH top_50 AS (SELECT name,
                       time,
                       CASE
                           WHEN indicator_pcp IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pcp AS FLOAT) END            AS indicator_pcp,
                       CASE
                           WHEN indicator_award IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_award AS FLOAT) END          AS indicator_award,
                       CASE
                           WHEN indicator_hici IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_hici AS FLOAT) END           AS indicator_hici,
                       CASE
                           WHEN indicator_pub IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pub AS FLOAT) END            AS indicator_pub,
                       CASE
                           WHEN indicator_ns IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_ns AS FLOAT) END             AS indicator_ns,
                       CASE
                           WHEN indicator_alumni IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_alumni AS FLOAT) END         AS indicator_alumni,
                       CASE WHEN region IN ('United_States', 'Ulnited_States') THEN 'United States' WHEN region IN ('ChiXa', 'Chin', 'Chia') THEN 'China' ELSE region END AS region,
                       (CASE
                            WHEN indicator_pcp IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                        CASE
                            WHEN indicator_award IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_hici IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_pub IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_ns IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_alumni IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_alumni AS FLOAT) END * 0.1) AS weighted_score
                FROM academic_ranking
                WHERE time = 2024
                  AND (
                    (CASE
                         WHEN indicator_pcp IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                     CASE
                         WHEN indicator_award IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_hici IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_pub IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_ns IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_alumni IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_alumni AS FLOAT) END * 0.1
                        ) IS NOT NULL
                    )
                ORDER BY weighted_score ASC
                LIMIT 50
)
SELECT region,COUNT(region) AS count
FROM top_50
GROUP BY region
ORDER BY count DESC;
"""

query10secondlast50 = """
    WITH top_50 AS (SELECT name,
                       time,
                       CASE
                           WHEN indicator_pcp IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pcp AS FLOAT) END            AS indicator_pcp,
                       CASE
                           WHEN indicator_award IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_award AS FLOAT) END          AS indicator_award,
                       CASE
                           WHEN indicator_hici IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_hici AS FLOAT) END           AS indicator_hici,
                       CASE
                           WHEN indicator_pub IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_pub AS FLOAT) END            AS indicator_pub,
                       CASE
                           WHEN indicator_ns IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_ns AS FLOAT) END             AS indicator_ns,
                       CASE
                           WHEN indicator_alumni IN
                                ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                 'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                 'F', 'W0', 'I', 's') THEN 0.0
                           ELSE CAST(indicator_alumni AS FLOAT) END         AS indicator_alumni,
                       CASE WHEN region IN ('United_States', 'Ulnited_States') THEN 'United States' WHEN region IN ('ChiXa', 'Chin', 'Chia') THEN 'China' ELSE region END AS region,
                       (CASE
                            WHEN indicator_pcp IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                        CASE
                            WHEN indicator_award IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_hici IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_pub IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_ns IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                        CASE
                            WHEN indicator_alumni IN
                                 ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0',
                                  'F0', '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''',
                                  'F', 'W0', 'I', 's') THEN 0.0
                            ELSE CAST(indicator_alumni AS FLOAT) END * 0.1) AS weighted_score
                FROM academic_ranking
                WHERE time = 2024
                  AND (
                    (CASE
                         WHEN indicator_pcp IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pcp AS FLOAT) END * 0.1 +
                     CASE
                         WHEN indicator_award IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_award AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_hici IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_hici AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_pub IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_pub AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_ns IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_ns AS FLOAT) END * 0.2 +
                     CASE
                         WHEN indicator_alumni IN
                              ('i0', 'm', 'F', 'J3', 'p', 'l', 'f', 'e', 'b', 'v', '''0''', 'D', '''9.2''', 'T0', 'F0',
                               '6.K5', 'Q', 'j', 'a1.3', '9.', 'Z0', 'k', '6W5', '6.', '6.E', 'p0', '''6.5''', 'F',
                               'W0', 'I', 's') THEN 0.0
                         ELSE CAST(indicator_alumni AS FLOAT) END * 0.1
                        ) IS NOT NULL
                    )
                ORDER BY weighted_score ASC
                LIMIT 50 OFFSET 50
)
SELECT region,COUNT(region) AS count
FROM top_50
GROUP BY region
ORDER BY count DESC;
"""

cursor.execute(query10)

results10 = []

for i,data in enumerate(cursor):
    results10.append(data)
    #print(data)

top50region, top50count = zip(*results10)

dftop = pd.DataFrame(columns=['region','count'])

for i in range(len(top50region)):
    dftop.loc[i] = [top50region[i],top50count[i]]



cursor.execute(query10mid)

results10mid = []

for i,data in enumerate(cursor):
    results10mid.append(data)
    #print(data)

mid50region, mid50count = zip(*results10mid)

dfmid = pd.DataFrame(columns=['region','count'])

for i in range(len(mid50region)):
    dfmid.loc[i] = [mid50region[i],mid50count[i]]


cursor.execute(query10secondlast50)

results10secondlast50 = []

for i,data in enumerate(cursor):
    results10secondlast50.append(data)
    #print(data)

secondlast50region, secondlast50count = zip(*results10secondlast50)

dfsecondlast50 = pd.DataFrame(columns=['region','count'])

for i in range(len(secondlast50region)):
    dfsecondlast50.loc[i] = [secondlast50region[i],secondlast50count[i]]


cursor.execute(query10last50)

results10last50 = []

for i,data in enumerate(cursor):
    results10last50.append(data)
    #print(data)

last50region, last50count = zip(*results10last50)

dflast50 = pd.DataFrame(columns=['region','count'])

for i in range(len(last50region)):
    dflast50.loc[i] = [last50region[i],last50count[i]]

fulldata = {
    "Top 50": dftop.set_index("region")["count"],
    "Mid 50": dfmid.set_index("region")["count"],
    "secondlast50": dfsecondlast50.set_index("region")["count"],
    "last50": dflast50.set_index("region")["count"],
}
combined_df = pd.DataFrame(fulldata).fillna(0)  # Fill NaN with 0 if any region is missing in subsets

regions = combined_df.index


countriescol = ['Australia', 'Belgium', 'Brazil', 'Canada', 'China', 'China-Hong Kong',
             'China-Taiwan', 'Colombia', 'Denmark', 'Egypt', 'Finland', 'France',
             'Germany', 'Ghana', 'Greece', 'India', 'Iran', 'Ireland', 'Israel',
             'Italy', 'Japan', 'Jordan', 'Morocco', 'Netherlands', 'Norway',
             'Pakistan', 'Poland', 'Russia', 'Saudi Arabia', 'Serbia', 'Singapore',
             'Slovakia', 'South Korea', 'Spain', 'Sweden', 'Switzerland', 'Tunisia',
             'Turkey', 'United Kingdom', 'United States']

palette = sns.color_palette("hsv", len(countriescol))

country_colors = {country: palette[i] for i, country in enumerate(countriescol)}
sns.set(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(12, 8))  # 2x2 grid

def plot_bar(ax, df, title):
    bar_colors = [country_colors[country] for country in df['region']]
    ax.bar(df['region'], df['count'], color=bar_colors, width=0.8)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_ylabel('Count', fontsize=12)
    #ax.set_xlabel('Region', fontsize=12)
    ax.tick_params(axis='x', rotation=60, labelsize=10)
    for tick in ax.get_xticklabels():
        tick.set_horizontalalignment('right')
    ax.grid(True, axis='y', linestyle='--', alpha=0.7)

plot_bar(axes[0, 0], dftop, 'Top 50')
plot_bar(axes[0, 1], dfmid, 'Mid 50')
plot_bar(axes[1, 0], dfsecondlast50, 'Second Last 50')
plot_bar(axes[1, 1], dflast50, 'Last 50')



plt.tight_layout()

plt.show()

cursor.close()
connection.close()
