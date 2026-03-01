import pandas as pd
from sqlalchemy import create_engine
from pathconfig import base_path


# Step 1: Load the Excel file
excel_file = base_path+"Global Innovation Index University-industry R&D collaboration.xlsx"  # Path to your Excel file
sheet_name = "Data"          # Update if the sheet name is different
columns_to_import = ["Economy Name", "Economy ISO3"]

# Load the Excel file and select specific columns
df = pd.read_excel(excel_file, sheet_name=sheet_name, usecols=columns_to_import)

df = df.drop_duplicates(subset=["Economy Name", "Economy ISO3"])

# Step 2: Connect to the PostgreSQL database
# Replace with your PostgreSQL connection details
engine = create_engine('postgresql+psycopg2://demo2:mysecretpassword@localhost:54321/postgres')

# Step 3: Write data to the PostgreSQL table
table_name = "iso3mapping"  # Target table name
df.to_sql(table_name, con=engine, if_exists='append', index=False)

print("Data successfully imported into PostgreSQL!")