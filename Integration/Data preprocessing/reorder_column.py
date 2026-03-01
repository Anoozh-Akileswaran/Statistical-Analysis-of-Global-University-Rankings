import os
import pandas as pd

# Define the column order
column_order = [
    "name", "code", "logo", "rank", "region", "region_code", "region_ranking",
    "score", "Indicator_Award", "indicator_HiCi", "indicator_N&S",
    "indicator_PUB", "indicator_PCP", "indicator_Alumni"]

# Directory containing the CSV files
input_directory = "json files"  # Change this to your directory path
output_directory = "json files"  # Directory to save reordered files

# Ensure output directory exists
os.makedirs(output_directory, exist_ok=True)

# Iterate through all files in the directory
for file_name in os.listdir(input_directory):
    if file_name.endswith(".csv"):  # Process only CSV files
        file_path = os.path.join(input_directory, file_name)

        # Read the CSV file
        df = pd.read_csv(file_path)

        # Reorder columns and exclude columns not in column_order
        df_reordered = df[column_order]

        # Save the reordered file to the output directory
        output_file_path = os.path.join(output_directory, file_name)
        df_reordered.to_csv(output_file_path, index=False)

        print(f"Processed and saved: {output_file_path}")
