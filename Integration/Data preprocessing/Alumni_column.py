import os
import pandas as pd

# Directory containing the CSV files
input_directory = "json files"  # Change this to your directory path
output_directory = "json files"  # Directory to save updated files

# Default value for the new column
default_value = "N/A"  # Change this to your desired default value, e.g., None, "N/A", etc.

# Ensure output directory exists
os.makedirs(output_directory, exist_ok=True)

# Iterate through all files in the directory
for file_name in os.listdir(input_directory):
    if file_name.endswith(".csv"):  # Process only CSV files
        file_path = os.path.join(input_directory, file_name)

        # Read the CSV file
        df = pd.read_csv(file_path)

        # Add the new column with the default value
        if 'indicator_Alumni' not in df.columns:
            df['indicator_Alumni'] = default_value

        # Save the updated file to the output directory
        output_file_path = os.path.join(output_directory, file_name)
        df.to_csv(output_file_path, index=False)

        print(f"Updated and saved: {output_file_path}")
