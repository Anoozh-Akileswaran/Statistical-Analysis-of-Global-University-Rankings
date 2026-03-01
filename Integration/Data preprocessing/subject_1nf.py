import pandas as pd
import os
import re

# Directory containing CSV files
input_directory = "THE World University Rankings 2011-2024"  # Replace with the directory containing your CSV files
output_directory = "THE World University Rankings 2011-2024"  # Replace with the directory for output files

# Ensure the output directory exists
os.makedirs(output_directory, exist_ok=True)

# Function to process each file
def process_file(file_path, file_name,output_directory):
    # Extract year from the file name
    year_match = re.search(r"(\d{4})", file_name)
    year = year_match.group(1) if year_match else "Unknown"

    # Load the original CSV file
    df = pd.read_csv(file_path)

    # Check if 'subject_offered' column exists
    if 'subjects_offered' not in df.columns:
        print(f"Skipping {file_path}: 'subjects_offered' column not found.")
        return

    # Normalize the data: Split the 'subject_offered' column into individual rows
    normalized_df = (
        df.assign(subjects_offered=df['subjects_offered'].str.split(','))
        .explode('subjects_offered')
        .reset_index(drop=True)
    )

    # Trim whitespace from the subjects
    normalized_df['subjects_offered'] = normalized_df['subjects_offered'].str.strip()

    # Add the 'year' column
    normalized_df['year'] = year

    # Reorder the columns for clarity
    normalized_df = normalized_df[['name', 'year', 'subjects_offered']]

    # Construct the output file name
    output_file_name = os.path.basename(file_path).replace('.csv', '_normalized.csv')
    output_file_path = os.path.join(output_directory, output_file_name)

    # Save the normalized data to a new CSV file
    normalized_df.to_csv(output_file_path, index=False)

    print(f"Processed and saved: {output_file_path}")

# Iterate through all files in the input directory
for file_name in os.listdir(input_directory):
    if file_name.endswith(".csv"):
        file_path = os.path.join(input_directory, file_name)
        process_file(file_path, file_name,output_directory)

print(f"All files in {input_directory} have been processed and saved in {output_directory}.")
