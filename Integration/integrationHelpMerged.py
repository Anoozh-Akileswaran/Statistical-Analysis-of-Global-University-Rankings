import pandas as pd
from sqlalchemy import create_engine
from pathconfig import base_path
files = [
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED1996_97_PP.csv", "Start_YEAR": 1996, "END_YEAR": 1997},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED1997_98_PP.csv", "Start_YEAR": 1997, "END_YEAR": 1998},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED1998_99_PP.csv", "Start_YEAR": 1998, "END_YEAR": 1999},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED1999_00_PP.csv", "Start_YEAR": 1999, "END_YEAR": 2000},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2000_01_PP.csv", "Start_YEAR": 2000, "END_YEAR": 2001},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2001_02_PP.csv", "Start_YEAR": 2001, "END_YEAR": 2002},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2002_03_PP.csv", "Start_YEAR": 2002, "END_YEAR": 2003},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2003_04_PP.csv", "Start_YEAR": 2003, "END_YEAR": 2004},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2004_05_PP.csv", "Start_YEAR": 2004, "END_YEAR": 2005},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2005_06_PP.csv", "Start_YEAR": 2005, "END_YEAR": 2006},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2006_07_PP.csv", "Start_YEAR": 2006, "END_YEAR": 2007},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2007_08_PP.csv", "Start_YEAR": 2007, "END_YEAR": 2008},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2008_09_PP.csv", "Start_YEAR": 2008, "END_YEAR": 2009},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2009_10_PP.csv", "Start_YEAR": 2009, "END_YEAR": 2010},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2010_11_PP.csv", "Start_YEAR": 2010, "END_YEAR": 2011},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2011_12_PP.csv", "Start_YEAR": 2011, "END_YEAR": 2012},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2012_13_PP.csv", "Start_YEAR": 2012, "END_YEAR": 2013},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2013_14_PP.csv", "Start_YEAR": 2013, "END_YEAR": 2014},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2014_15_PP.csv", "Start_YEAR": 2014, "END_YEAR": 2015},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2015_16_PP.csv", "Start_YEAR": 2015, "END_YEAR": 2016},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2016_17_PP.csv", "Start_YEAR": 2016, "END_YEAR": 2017},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2017_18_PP.csv", "Start_YEAR": 2017, "END_YEAR": 2018},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2018_19_PP.csv", "Start_YEAR": 2018, "END_YEAR": 2019},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2019_20_PP.csv", "Start_YEAR": 2019, "END_YEAR": 2020},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2020_21_PP.csv", "Start_YEAR": 2020, "END_YEAR": 2021},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2021_22_PP.csv", "Start_YEAR": 2021, "END_YEAR": 2022},
    {"path": base_path+"Comprehensive U.S. College Scorecard Data/MERGED2022_23_PP.csv", "Start_YEAR": 2022, "END_YEAR": 2023}
]

# PostgreSQL connection
engine = create_engine('postgresql+psycopg2://demo2:mysecretpassword@localhost:54321/postgres')

# Loop through files
for file in files:
    # Load CSV, skipping the first 3 rows
    df = pd.read_csv(file["path"], skiprows=0)

    # Split columns into four DataFrames
    df1 = df.iloc[:, :545]
    df2 = df.iloc[:, 545:1104]
    df3 = df.iloc[:, 1104:1653]
    df4 = df.iloc[:, 1653:2196]
    df5 = df.iloc[:, 2196:2747]
    df6 = df.iloc[:, 2747:]

    # Add extra columns
    for df_split in [df1, df2, df3, df4, df5, df6]:
        df_split["Start_YEAR"] = file["Start_YEAR"]
        df_split["END_YEAR"] = file["END_YEAR"]

    unitid_column = df.iloc[:, 0]  # Assuming UNITID is the first column in the original DataFrame
    df1["UNITID"] = unitid_column
    df2["UNITID"] = unitid_column
    df3["UNITID"] = unitid_column
    df4["UNITID"] = unitid_column
    df5["UNITID"] = unitid_column
    df6["UNITID"] = unitid_column

    instnm_column = df.iloc[:, 3]
    df2["INSTNM"] = instnm_column
    df3["INSTNM"] = instnm_column
    df4["INSTNM"] = instnm_column
    df5["INSTNM"] = instnm_column
    df6["INSTNM"] = instnm_column

    # Reorder the columns so that UNITID is first in all DataFrames
    df1 = df1[['UNITID'] + [col for col in df1.columns if col != 'UNITID']]
    df2 = df2[['UNITID', 'INSTNM'] + [col for col in df2.columns if col not in ['UNITID', 'INSTNM']]]
    df3 = df3[['UNITID', 'INSTNM'] + [col for col in df3.columns if col not in ['UNITID', 'INSTNM']]]
    df4 = df4[['UNITID', 'INSTNM'] + [col for col in df4.columns if col not in ['UNITID', 'INSTNM']]]
    df5 = df5[['UNITID', 'INSTNM'] + [col for col in df5.columns if col not in ['UNITID', 'INSTNM']]]
    df6 = df6[['UNITID', 'INSTNM'] + [col for col in df6.columns if col not in ['UNITID', 'INSTNM']]]

    # Write DataFrames to PostgreSQL tables
    df1.to_sql('merged1', con=engine, if_exists='append', index=False)
    df2.to_sql('merged2', con=engine, if_exists='append', index=False)
    df3.to_sql('merged3', con=engine, if_exists='append', index=False)
    df4.to_sql('merged4', con=engine, if_exists='append', index=False)
    df5.to_sql('merged5', con=engine, if_exists='append', index=False)
    df6.to_sql('merged6', con=engine, if_exists='append', index=False)

    print(f"Data from {file['path']} has been imported successfully.")

print("All files have been processed and imported.")
