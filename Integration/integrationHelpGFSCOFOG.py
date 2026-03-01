import pandas as pd
from sqlalchemy import create_engine
from pathconfig import base_path


excel_file = base_path+"Government Finance Statistics (GFS), Expenditure by Function of Government (COFOG).xlsx"
sheet_name = "Data"          # Update if the sheet name is different
columns_to_import = ["Economy Name", "Indicator ID", "Attribute 1", "Partner", "Attribute 2", "Attribute 3", "1972", "1973", "1974", "1975", "1976", "1977", "1978", "1979", "1980", "1981", "1982", "1983", "1984", "1985", "1986", "1987", "1988", "1989", "1990", "1991", "1992", "1993", "1994", "1995", "1996", "1997", "1998", "1999", "2000", "2001", "2002", "2003", "2004", "2005", "2006", "2007", "2008", "2009", "2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022"]

df = pd.read_excel(excel_file, sheet_name=sheet_name, usecols=columns_to_import)

engine = create_engine('postgresql+psycopg2://demo2:mysecretpassword@localhost:54321/postgres')

table_name = "gfscofog"  # Target table name
df.to_sql(table_name, con=engine, if_exists='append', index=False)

print("Data successfully imported into PostgreSQL!")