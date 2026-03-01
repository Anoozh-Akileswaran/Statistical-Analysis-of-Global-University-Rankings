import pandas as pd
from sqlalchemy import create_engine
from pathconfig import base_path


excel_file = base_path+"Global Innovation Index University-industry R&D collaboration.xlsx"  # Path to your Excel file
sheet_name = "Data"          # Update if the sheet name is different
columns_to_import = ["Economy Name", "Indicator ID", "Attribute 1", "Partner", "Attribute 2", "Attribute 3", "2013", "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022"]

df = pd.read_excel(excel_file, sheet_name=sheet_name, usecols=columns_to_import)

engine = create_engine('postgresql+psycopg2://demo2:mysecretpassword@localhost:54321/postgres')

table_name = "globalinnovationindex"  # Target table name
df.to_sql(table_name, con=engine, if_exists='append', index=False)

print("Data successfully imported into PostgreSQL!")
