import json
import csv
import re
import os

def fix_and_convert_json_to_csv(json_file_path):
    try:
        # Step 1: Read the raw JSON file as plain text
        with open(json_file_path, 'r', encoding='utf-8') as json_file:
            json_data = json_file.read()

        # Step 2: Fix malformed JSON
        # Replace improperly concatenated JSON objects (e.g., `}{"key":...}`) with a comma (`,`)
        json_data_corrected = re.sub(r'\}\s*\{', '},{', json_data)

        # Remove trailing commas before closing brackets (e.g., `},]`)
        json_data_corrected = re.sub(r',\s*]', ']', json_data_corrected)

        # Ensure the entire content is wrapped in an array
        if not json_data_corrected.startswith('['):
            json_data_corrected = f"[{json_data_corrected}"

        # Step 3: Parse the corrected JSON data
        data = json.loads(json_data_corrected)

        # Step 4: Dynamically determine fieldnames (headers) for CSV
        fieldnames = set()
        for record in data:
            fieldnames.update(record.keys())  # Collect all unique keys

        # Convert the set of fieldnames to a sorted list (for consistent order)
        fieldnames = sorted(fieldnames)

        # Step 5: Create the CSV file path
        csv_file_path = os.path.splitext(json_file_path)[0] + '.csv'

        # Step 6: Write the corrected JSON data to CSV
        with open(csv_file_path, mode='w', newline='', encoding='utf-8') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

            # Write the header (column names)
            writer.writeheader()

            # Write the data rows
            for record in data:
                writer.writerow(record)

        print(f"Data from {json_file_path} has been written to {csv_file_path}")

    except json.JSONDecodeError as e:
        print(f"Error: The file {json_file_path} contains invalid JSON. Details: {e}")
    except Exception as e:
        print(f"Unexpected error while processing {json_file_path}: {e}")

def process_json_files_in_directory(directory_path):
    # Step 1: Get a list of all .json files in the directory
    json_files = [f for f in os.listdir(directory_path) if f.endswith('.json')]

    # Step 2: Process each file
    for json_file in json_files:
        json_file_path = os.path.join(directory_path, json_file)
        fix_and_convert_json_to_csv(json_file_path)

# Specify the directory containing the JSON files
directory_path = 'json files'

# Step 3: Process all JSON files in the specified directory
process_json_files_in_directory(directory_path)
