import pandas as pd
import os

# Directory containing CSV files
input_directory = "THE World University Rankings 2011-2024"  # Replace with the directory containing your CSV files


# Function to process each file and remove the 'subject_offered' column
def remove_subject_offered(file_path):
    # Load the CSV file
    df = pd.read_csv(file_path)

    # Check if 'subject_offered' column exists
    if 'subjects_offered' in df.columns:
        # Drop the column
        df.drop(columns=['subjects_offered'], inplace=True)

        # Save the updated DataFrame back to the same file
        df.to_csv(file_path, index=False)
        print(f"Processed and updated: {file_path}")
    else:
        print(f"'subjects_offered' column not found in: {file_path}, skipping.")


# Iterate through all files in the directory
for file_name in os.listdir(input_directory):
    if file_name.endswith(".csv") and (file_name.find("normalized") == -1):
        file_path = os.path.join(input_directory, file_name)
        remove_subject_offered(file_path)

print(f"All files in {input_directory} have been processed.")
