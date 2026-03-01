import pandas as pd
from sqlalchemy import create_engine
from pathconfig import base_path

excel_files = [
    base_path+"Global Innovation Index University-industry R&D collaboration.xlsx",
    base_path+"Government Finance Statistics (GFS), Expenditure by Function of Government (COFOG).xlsx",  # Add your file paths here
    base_path+"WEF Global Competitiveness Index.xlsx"
]

engine = create_engine('postgresql+psycopg2://demo2:mysecretpassword@localhost:54321/postgres')

for excel_file in excel_files:
    sheet_name = "Data"
    columns_to_import = ["Indicator ID", "Indicator"]

    df = pd.read_excel(excel_file, sheet_name=sheet_name, usecols=columns_to_import)

    df = df.drop_duplicates(subset=["Indicator ID", "Indicator"]) #duplicates removed

    table_name = "indicatoridmapping"  # Target table name
    df.to_sql(table_name, con=engine, if_exists='append', index=False)

    print(f"Data from {excel_file} successfully imported into PostgreSQL!")

print("All specified files have been successfully imported into PostgreSQL!")