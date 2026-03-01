import os
import pandas as pd
import re

# Define the directory containing the CSV files
input_directory = "json files"  # Replace with the actual directory path

# Define the list of columns to keep
columns_to_keep = [
    "code", "Indicator_Award", "indicator_HiCi", "indicator_N&S",
    "indicator_PCP", "indicator_PUB", "logo", "name", "rank",
    "region", "region_code", "region_ranking", "score"
]

# Function to normalize column names (e.g., lowercase and remove non-alphanumeric characters)
def normalize_column_name(column_name):
    return re.sub(r"[^a-z0-9]", "", column_name.lower())

for i in range(2):
    # Process each file in the directory
    for file_name in os.listdir(input_directory):
        if file_name.endswith(".csv"):  # Only process CSV files
            file_path = os.path.join(input_directory, file_name)

            # Read the CSV file
            df = pd.read_csv(file_path)

            # Create a mapping of normalized column names to the original column names
            normalized_columns = {normalize_column_name(col): col for col in df.columns}

            # Create a dictionary to map target columns (from columns_to_keep) to source columns
            column_mapping = {}

            for target_col in columns_to_keep:
                normalized_target = normalize_column_name(target_col)
                column_mapping[target_col] = [
                    original for normalized, original in normalized_columns.items()
                    if normalized == normalized_target
                ]

            # Consolidate columns
            for target_col, source_cols in column_mapping.items():
                if len(source_cols) > 1:
                    # Merge all source columns into the target column
                    df[target_col] = df[source_cols].bfill(axis=1)[source_cols[0]]
                    # Drop duplicate columns, keeping the target column
                    df.drop(columns=[col for col in source_cols if col != target_col], inplace=True)
                elif len(source_cols) == 1:
                    # Rename the single matching column to the target column
                    df.rename(columns={source_cols[0]: target_col}, inplace=True)

            # Drop any columns that are not in columns_to_keep
            df = df[columns_to_keep]

            # Save the compacted DataFrame to the same file name
            df.to_csv(file_path, index=False)
            print(f"Processed and saved: {file_path}")
