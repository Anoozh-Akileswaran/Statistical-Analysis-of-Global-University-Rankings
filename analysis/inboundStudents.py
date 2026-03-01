import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os
import geopandas as gpd

connection = psycopg2.connect(database='postgres', user="demo2", password='mysecretpassword', host="localhost", port=54321)

cursor = connection.cursor()

#SELECT CASE only for visualization purposes
query13 = '''
    SELECT CASE WHEN country IN ('Türkiye') THEN 'Turkey' WHEN country IN ('Russian Federation') THEN 'Russia' WHEN country IN ('United Kingdom of Great Britain and Northern Ireland') THEN 'United Kingdom' ELSE country END AS country, 
    COALESCE(MAX(value)/1000000, 0) AS maximumValue
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, both sexes (number)'
          AND CHAR_LENGTH(unesco.location) = 3 AND time > 2017
    GROUP BY country
    ORDER BY maximumValue DESC
    LIMIT 10;
'''

query13least20 = '''
    SELECT CASE WHEN country IN ('Lao People''s Democratic Republic') THEN 'Laos' WHEN country IN ('Brunei Darussalam') THEN 'Brunei' ELSE country END AS country, 
    COALESCE(MAX(value)/1000000, 0) AS maximumValue
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, both sexes (number)'
          AND CHAR_LENGTH(unesco.location) = 3 AND time > 2017
    GROUP BY country
    ORDER BY maximumValue ASC
    LIMIT 20 OFFSET 10;
'''

cursor.execute(query13)

results13 = []

for i,data in enumerate(cursor):
    results13.append(data)

inboundtop10country, inboundtop10maxval = zip(*results13)

dfinboundtop10 = pd.DataFrame(columns=['region','count'])
dfinboundtop10least20 = pd.DataFrame(columns=['region','count'])

cursor.execute(query13least20)

results13least20 = []

for i,data in enumerate(cursor):
    results13least20.append(data)

inboundleast20country, inboundleast20maxval = zip(*results13least20)

for i in range(len(inboundtop10country)):
    dfinboundtop10.loc[i] = [inboundtop10country[i],inboundtop10maxval[i]]
    dfinboundtop10least20.loc[i] = [inboundtop10country[i],inboundtop10maxval[i]]

for i in range(len(inboundleast20country)):
    dfinboundtop10least20.loc[len(inboundtop10country)+1+i] = [inboundleast20country[i],inboundleast20maxval[i]]

shapefile_path = 'C:/Users/bprab/Downloads/110m_cultural/ne_110m_admin_0_countries.shp'
world = gpd.read_file(shapefile_path)

inboundtop10least20country = []
inboundtop10least20maxval = []

for i in range(len(inboundtop10country)):
    inboundtop10least20country.append(inboundtop10country[i])
    inboundtop10least20maxval.append(inboundtop10maxval[i])

for i in range(len(inboundtop10country)):
    inboundtop10least20country.append(inboundleast20country[i])
    inboundtop10least20maxval.append(inboundleast20maxval[i])

df_country_data = pd.DataFrame({
    'region': inboundtop10least20country,
    'count': inboundtop10least20maxval
})

world = world.merge(df_country_data, left_on='NAME', right_on='region', how='left')
palette = sns.color_palette("Spectral", as_cmap=True)

fig, ax = plt.subplots(1, 1, figsize=(12, 8))

world.boundary.plot(ax=ax, linewidth=1, color='k')
world.plot(column='count', ax=ax, legend=True,
           legend_kwds={'label': "Number of students (in million)", 'orientation': "horizontal"},
           cmap=palette, figsize=(12, 8))


# Set plot title
ax.set_title('World Map of Inbound Internationally Mobile Students', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()



countriescol = ['Australia', 'Belgium', 'Brazil', 'Canada', 'China', 'China-Hong Kong',
             'China-Taiwan', 'Colombia', 'Denmark', 'Egypt', 'Finland', 'France',
             'Germany', 'Ghana', 'Greece', 'India', 'Iran', 'Ireland', 'Israel',
             'Italy', 'Japan', 'Jordan', 'Morocco', 'Netherlands', 'Norway',
             'Pakistan', 'Poland', 'Russia', 'Saudi Arabia', 'Serbia', 'Singapore',
             'Slovakia', 'South Korea', 'Spain', 'Sweden', 'Switzerland', 'Tunisia',
             'Turkey', 'United Kingdom', 'United States of America', 'United Arab Emirates', 'Tonga',
                'Bermuda', 'Lesotho', 'Marshall Islands', 'British Virgin Islands', 'Samoa', 'Cabo Verde',
                'Turkmenistan', 'Turks and Caicos Islands', 'Belize', 'Andorra', 'Mauritania', 'Saint Lucia',
                'Myanmar', 'Cambodia', 'Laos', 'Brunei', 'Mozambique', 'Liechtenstein', 'San Marino']

palette = sns.color_palette("hsv", len(countriescol))

country_colors = {country: palette[i] for i, country in enumerate(countriescol)}

sns.set(style="whitegrid")
fig, ax = plt.subplots(figsize=(10, 6))

def plot_bar(ax, df, title):
    bar_colors = [country_colors[country] for country in df['region']]  # Assign colors
    ax.bar(df['region'], df['count'], color=bar_colors, width=0.8)
    ax.set_title(title, fontsize=16, fontweight='bold')
    ax.set_ylabel('Count', fontsize=12)
    ax.set_xlabel('Country', fontsize=12)
    ax.tick_params(axis='x', rotation=60, labelsize=10)
    for tick in ax.get_xticklabels():
        tick.set_horizontalalignment('right')
    ax.grid(True, axis='y', linestyle='--', alpha=0.7)

plot_bar(ax, dfinboundtop10, 'Top 10 Countries for Inbound Students (in million)')

plt.tight_layout()

plt.show()

query13Europe = '''
    SELECT CASE WHEN country IN ('United States of America') THEN 'US' WHEN country IN ('United Kingdom of Great Britain and Northern Ireland') THEN 'UK' WHEN country IN ('Russian Federation') THEN 'Russia' WHEN country IN ('Türkiye') THEN 'Turkey' ELSE country END AS country, COALESCE(MAX(value), 0) AS maxVal
    FROM unesco
    WHERE indicator LIKE 'Inbound internationally mobile students from Europe, both sexes (number)'
    AND time >2017 AND CHAR_LENGTH(unesco.location) = 3
    GROUP BY country
    ORDER BY maxVal DESC
    LIMIT 5;
'''
cursor.execute(query13Europe)

results13Europe = []
dfresults13Europe = pd.DataFrame(columns=['region','value'])

for i,data in enumerate(cursor):
    results13Europe.append(data)

result13Europecountry, result13Europemaxval = zip(*results13Europe)

for i in range(len(result13Europecountry)):
    dfresults13Europe.loc[i] = [result13Europecountry[i],result13Europemaxval[i]]

query13Asia = '''
    SELECT CASE WHEN country IN ('United States of America') THEN 'US' WHEN country IN ('United Kingdom of Great Britain and Northern Ireland') THEN 'UK' WHEN country IN ('Russian Federation') THEN 'Russia' WHEN country IN ('Türkiye') THEN 'Turkey' ELSE country END AS country, COALESCE(MAX(value), 0) AS maxVal
    FROM unesco
    WHERE indicator LIKE 'Inbound internationally mobile students from Asia, both sexes (number)'
    AND time >2017 AND CHAR_LENGTH(unesco.location) = 3
    GROUP BY country
    ORDER BY maxVal DESC
    LIMIT 5;
'''

cursor.execute(query13Asia)

results13Asia = []
dfresults13Asia = pd.DataFrame(columns=['region','value'])

for i,data in enumerate(cursor):
    results13Asia.append(data)

result13Asiacountry, result13Asiamaxval = zip(*results13Asia)

for i in range(len(result13Asiacountry)):
    dfresults13Asia.loc[i] = [result13Asiacountry[i],result13Asiamaxval[i]]

query13Africa = '''
    SELECT CASE WHEN country IN ('United States of America') THEN 'US' WHEN country IN ('United Kingdom of Great Britain and Northern Ireland') THEN 'UK' WHEN country IN ('Russian Federation') THEN 'Russia' WHEN country IN ('Türkiye') THEN 'Turkey' ELSE country END AS country, COALESCE(MAX(value), 0) AS maxVal
    FROM unesco
    WHERE indicator LIKE 'Inbound internationally mobile students from Africa, both sexes (number)'
    AND time >2017 AND CHAR_LENGTH(unesco.location) = 3
    GROUP BY country
    ORDER BY maxVal DESC
    LIMIT 5;
'''

cursor.execute(query13Africa)

results13Africa = []
dfresults13Africa = pd.DataFrame(columns=['region','value'])

for i,data in enumerate(cursor):
    results13Africa.append(data)

result13Africacountry, result13Africamaxval = zip(*results13Africa)

for i in range(len(result13Africacountry)):
    dfresults13Africa.loc[i] = [result13Africacountry[i],result13Africamaxval[i]]

query13North = '''
    SELECT CASE WHEN country IN ('United States of America') THEN 'US' WHEN country IN ('United Kingdom of Great Britain and Northern Ireland') THEN 'UK' WHEN country IN ('Russian Federation') THEN 'Russia' WHEN country IN ('Türkiye') THEN 'Turkey' ELSE country END AS country, COALESCE(MAX(value), 0) AS maxVal
    FROM unesco
    WHERE indicator LIKE 'Inbound internationally mobile students from North America, both sexes (number)'
    AND time >2017 AND CHAR_LENGTH(unesco.location) = 3
    GROUP BY country
    ORDER BY maxVal DESC
    LIMIT 5;
'''

cursor.execute(query13North)

results13North = []
dfresults13North = pd.DataFrame(columns=['region','value'])

for i,data in enumerate(cursor):
    results13North.append(data)

result13Northcountry, result13Northmaxval = zip(*results13North)

for i in range(len(result13Northcountry)):
    dfresults13North.loc[i] = [result13Northcountry[i],result13Northmaxval[i]]

countriescol = ['Australia', 'Belgium', 'Brazil', 'Canada', 'China', 'China-Hong Kong',
             'China-Taiwan', 'Colombia', 'Denmark', 'Egypt', 'Finland', 'France','Lesotho', 'Marshall Islands',
                'UK', 'Laos', 'Brunei','Germany', 'Ghana', 'Greece', 'India', 'Iran', 'Ireland', 'Israel',
             'Italy', 'Japan', 'Jordan', 'Morocco', 'Netherlands', 'Norway',
             'Pakistan', 'Poland', 'Russia', 'Saudi Arabia', 'Serbia', 'Singapore',
             'Slovakia', 'South Korea', 'Spain', 'Sweden', 'Switzerland', 'Tunisia',
             'Turkey', 'United Kingdom', 'British Virgin Islands','Mexico','Austria','Bermuda', 'Samoa',
                'United States of America', 'United Arab Emirates', 'Tonga',
             'Cabo Verde', 'Turkmenistan', 'Turks and Caicos Islands','US', 'Belize', 'Andorra', 'Mauritania', 'Saint Lucia',
                'Myanmar', 'Cambodia', 'Mozambique', 'Liechtenstein', 'San Marino']

palette = sns.color_palette("hsv", len(countriescol))

dfs = {
    "Europe": dfresults13Europe,
    "Asia": dfresults13Asia,
    "Africa": dfresults13Africa,
    "North America": dfresults13North
}
country_colors = {country: palette[i] for i, country in enumerate(countriescol)}
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

def plot_bar(ax, df, title):
    # Map colors to countries
    bar_colors = [country_colors.get(region, 'gray') for region in df['region']]
    sns.barplot(
        ax=ax,
        x='region',
        y='value',
        data=df,
        palette=bar_colors
    )
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_ylabel('Number of Students', fontsize=12)
    ax.set_xlabel(' ')
    ax.tick_params(axis='x', rotation=60, labelsize=10)
    for tick in ax.get_xticklabels():
        tick.set_horizontalalignment('right')
    ax.grid(True, axis='y', linestyle='--', alpha=0.7)

titles = ["Europe", "Asia", "Africa", "North America"]
for ax, (title, df) in zip(axes.flat, dfs.items()):
    plot_bar(ax, df, title)

plt.tight_layout()
plt.show()


query13Europemale = '''
    SELECT value
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Europe'
'''

cursor.execute(query13Europemale)
results13Europemale = [data[0] for data in cursor]
dfresults13Europemale = pd.DataFrame(results13Europemale, columns=['value'])

print(dfresults13Europemale)

query13Europefemale = '''
    SELECT value
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Europe'
'''

cursor.execute(query13Europefemale)
results13Europefemale = [data[0] for data in cursor]
dfresults13Europefemale = pd.DataFrame(results13Europefemale, columns=['value'])

print(dfresults13Europefemale)

query13AfricamaleNorth = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Northern Africa'
'''

cursor.execute(query13AfricamaleNorth)
results13AfricamaleNorth = [data[0] for data in cursor]
sum_northern_africa = sum(results13AfricamaleNorth)

query13AfricamaleSub = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Sub-Saharan Africa'
'''

cursor.execute(query13AfricamaleSub)
results13AfricamaleSub = [data[0] for data in cursor]
sum_sub_africa = sum(results13AfricamaleSub)

total_male_africa = sum_northern_africa + sum_sub_africa

dfresults13AfricaMale = pd.DataFrame({'value': [total_male_africa]})

query13AfricaFemaleNorth = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Northern Africa'
'''

cursor.execute(query13AfricaFemaleNorth)
results13AfricaFemaleNorth = [data[0] for data in cursor]
sum_northern_africa_fem = sum(results13AfricaFemaleNorth)

query13AfricaFemaleSub = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Sub-Saharan Africa'
'''

cursor.execute(query13AfricaFemaleSub)
results13AfricaFemaleSub = [data[0] for data in cursor]
sum_sub_africafem = sum(results13AfricaFemaleSub)

total_Female_africa = sum_northern_africa_fem + sum_sub_africafem

dfresults13AfricaFemale = pd.DataFrame({'value': [total_Female_africa]})


#ASIA


query13AsiamaleCaS = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Central and Southern Asia'
'''

cursor.execute(query13AsiamaleCaS)
results13AsiamaleCaS = [data[0] for data in cursor]
sum_CaS_asia = sum(results13AsiamaleCaS)

query13AsiamaleEaSE = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Eastern and South-Eastern Asia'
'''

cursor.execute(query13AsiamaleEaSE)
results13AsiamaleEaSE = [data[0] for data in cursor]
sum_EaSE_asia = sum(results13AsiamaleEaSE)

query13AsiamaleW = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Western Asia'
'''

cursor.execute(query13AsiamaleW)
results13AsiamaleW = [data[0] for data in cursor]
sum_W_asia = sum(results13AsiamaleW)


total_male_asia = sum_CaS_asia + sum_EaSE_asia + sum_W_asia

dfresults13Asiamale = pd.DataFrame({'value': [total_male_asia]})

query13AsiafemaleCaS = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Central and Southern Asia'
'''

cursor.execute(query13AsiafemaleCaS)
results13AsiafemaleCaS = [data[0] for data in cursor]
sum_CaS_asiafe = sum(results13AsiafemaleCaS)

query13AsiafemaleEaSE = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Eastern and South-Eastern Asia'
'''

cursor.execute(query13AsiafemaleEaSE)
results13AsiafemaleEaSE = [data[0] for data in cursor]
sum_EaSE_asiafe = sum(results13AsiafemaleEaSE)

query13AsiafemaleW = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Western Asia'
'''

cursor.execute(query13AsiafemaleW)
results13AsiafemaleW = [data[0] for data in cursor]
sum_W_asiafe = sum(results13AsiafemaleW)


total_female_asia = sum_CaS_asiafe + sum_EaSE_asiafe + sum_W_asiafe

dfresults13Asiafemale = pd.DataFrame({'value': [total_female_asia]})


#NORTH AMERICA
query13NorthAmericamale = '''
    SELECT value
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Northern America '
'''

cursor.execute(query13NorthAmericamale)
results13NorthAmericamale = [data[0] for data in cursor]
dfresults13NorthAmericamale = pd.DataFrame(results13NorthAmericamale, columns=['value'])


query13NorthAmericafemale = '''
    SELECT value
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Northern America '
'''

cursor.execute(query13NorthAmericafemale)
results13NorthAmericafemale = [data[0] for data in cursor]
dfresults13NorthAmericafemale = pd.DataFrame(results13NorthAmericafemale, columns=['value'])

#LATIN AMERICA
query13LatinAmericamale = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Latin America and the Caribbean'
'''

cursor.execute(query13LatinAmericamale)
results13LatinAmericamale = [data[0] for data in cursor]
dfresults13LatinAmericamale = pd.DataFrame(results13LatinAmericamale, columns=['value'])


query13LatinAmericafemale = '''
    SELECT COALESCE(MAX(value), 0)
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Latin America and the Caribbean'
'''

cursor.execute(query13LatinAmericafemale)
results13LatinAmericafemale = [data[0] for data in cursor]
dfresults13LatinAmericafemale = pd.DataFrame(results13LatinAmericafemale, columns=['value'])

#OCEANIA
print('Oceania')
query13Oceaniamale = '''
    SELECT value
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, male (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Oceania'
'''

cursor.execute(query13Oceaniamale)
results13Oceaniamale = [data[0] for data in cursor]
dfresults13Oceaniamale = pd.DataFrame(results13Oceaniamale, columns=['value'])


query13Oceaniafemale = '''
    SELECT value
    FROM unesco
    WHERE indicator LIKE 'Total inbound internationally mobile students, female (number)'
      AND CHAR_LENGTH(unesco.location) != 3 AND time = 2022 AND country = 'Oceania'
'''

cursor.execute(query13Oceaniafemale)
results13Oceaniafemale = [data[0] for data in cursor]
dfresults13Oceaniafemale = pd.DataFrame(results13Oceaniafemale, columns=['value'])

print(dfresults13Oceaniamale)
print(dfresults13Oceaniafemale)

male_europe = dfresults13Europemale['value'].sum()
female_europe = dfresults13Europefemale['value'].sum()

male_asia = dfresults13Asiamale['value'].sum()
female_asia = dfresults13Asiafemale['value'].sum()

male_africa = dfresults13AfricaMale['value'].sum()
female_africa = dfresults13AfricaFemale['value'].sum()

male_north_america = dfresults13NorthAmericamale['value'].sum()
female_north_america = dfresults13NorthAmericafemale['value'].sum()

male_south_america = dfresults13LatinAmericamale['value'].sum()
female_south_america = dfresults13LatinAmericafemale['value'].sum()

male_oceania = dfresults13Oceaniamale['value'].sum()
female_oceania = dfresults13Oceaniafemale['value'].sum()

dataMaleFemale = {
    "Europe": {"male": male_europe, "female": female_europe},
    "Asia": {"male": male_asia, "female": female_asia},
    "Africa": {"male": male_africa, "female": female_africa},
    "North America": {"male": male_north_america, "female": female_north_america},
    "Latin America": {"male": male_south_america, "female": female_south_america},
    "Oceania": {"male": male_oceania, "female": female_oceania},
}



def plot_pie(ax, male, female, title):
    sizes = [male, female]
    labels = ["Male", "Female"]
    colors = ["#1f77b4", "#ff7f0e"]  # Custom colors for male and female
    ax.pie(
        sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors
    )
    ax.set_title(title, fontsize=14, fontweight="bold")

fig, axes = plt.subplots(2, 3, figsize=(15, 10))

axes = axes.flatten()

for i, (continent, values) in enumerate(dataMaleFemale.items()):
    plot_pie(axes[i], values["male"], values["female"], continent)

# Adjust layout
plt.tight_layout()
plt.show()

cursor.close()
connection.close()