import pandas as pd

# Load the Excel file
xlsx_file = 'Education Statistics.xlsx'

# Specify the sheet name (or use sheet_name=None to load all sheets)
df = pd.read_excel(xlsx_file, sheet_name=0)

# Save to CSV
df.to_csv('Education Statistics.csv', index=False)
