import pandas as pd
from sqlalchemy import create_engine
from pathconfig import base_path


excel_files = [
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2000.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2001.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2002.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2003.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2004.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2005.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2006.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2007.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2008.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2009.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2010.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2011.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2012.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2013.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2014.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2015.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2016.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2017.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2018.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2019.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2020.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2021.xlsx",
    base_path+"Comprehensive U.S. College Scorecard Data/Crosswalks/Crosswalks/CW2022_preliminary.xlsx",
]

engine = create_engine('postgresql+psycopg2://demo2:mysecretpassword@localhost:54321/postgres')

start_year = 2000

for i, excel_file in enumerate(excel_files):
    sheet_name = "Crosswalk"
    columns_to_import = ["OPEID", "IPEDSMatch", "AddMatch", "Source", "PEPSSchname", "PEPSLocname", "PEPSEligCert", "IPEDSInstnm", "IPEDSPSET4FLG", "f1sysnam", "IPEDSrpt", "OPEIDMain", "IPEDSMain", "PY_UNITID", "PYNotes", "PY_OPEID", "COA1", "COA2", "COA3", "COA4", "COA5"]

    df = pd.read_excel(excel_file, sheet_name=sheet_name, usecols=columns_to_import)

    year = start_year + i
    df["Year"] = year

    df = df.drop_duplicates(subset=["OPEID", "IPEDSMatch", "AddMatch", "Source", "PEPSSchname", "PEPSLocname", "PEPSEligCert", "IPEDSInstnm", "IPEDSPSET4FLG", "f1sysnam", "IPEDSrpt", "OPEIDMain", "IPEDSMain", "PY_UNITID", "PYNotes", "PY_OPEID", "COA1", "COA2", "COA3", "COA4", "COA5"]) #duplicates removed

    table_name = "crosswalk"  # Target table name
    df.to_sql(table_name, con=engine, if_exists='append', index=False)

    print(f"Data from {excel_file} successfully imported into PostgreSQL!")

print("All specified files have been successfully imported into PostgreSQL!")