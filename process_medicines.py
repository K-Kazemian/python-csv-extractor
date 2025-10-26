import csv
import sys


INPUT_FILENAME = 'medicines.csv'

OUTPUT_FILENAME = 'extracted_medicines.csv'

COLUMNS_TO_EXTRACT = [
    'Name of medicine',
    'Active substance',
    'Therapeutic area (MeSH)'
]

ROWS_TO_SKIP = 8

def process_medicine_data():
    """
    Reads the input CSV, extracts specific columns, 
    and writes them to a new CSV file.
    """
    print(f"Starting to process '{INPUT_FILENAME}'...")

    try:
       
        with open(INPUT_FILENAME, mode='r', encoding='latin-1', newline='') as infile:
            reader = csv.reader(infile)
            
            try:
                for _ in range(ROWS_TO_SKIP):
                    next(reader)
            except StopIteration:
                print(f"Error: File '{INPUT_FILENAME}' has fewer than {ROWS_TO_SKIP} rows.")
                return

            try:
                header = next(reader)
            except StopIteration:
                print("Error: Could not read header row after skipping.")
                return

            
            col_indices = []
            for col_name in COLUMNS_TO_EXTRACT:
                try:
                    index = header.index(col_name)
                    col_indices.append(index)
                except ValueError:
                    print(f"Error: Column '{col_name}' not found in the file header.")
                    print("Please check the 'COLUMNS_TO_EXTRACT' list in the script.")
                    return

            
            with open(OUTPUT_FILENAME, mode='w', encoding='utf-8', newline='') as outfile:
                writer = csv.writer(outfile)
                
                writer.writerow(COLUMNS_TO_EXTRACT)
                
                row_count = 0
                for row in reader:
                    if row and len(row) > max(col_indices):
                        extracted_data = [row[i] for i in col_indices]
                        writer.writerow(extracted_data)
                        row_count += 1
                
                print(f"Successfully processed {row_count} medicine entries.")
                print(f"Data saved to '{OUTPUT_FILENAME}'")

    except FileNotFoundError:
        print(f"Error: The file '{INPUT_FILENAME}' was not found.")
        print("Please make sure it's in the same directory as this script and named correctly.")
    except UnicodeDecodeError:
        print(f"Error: Failed to decode the file using 'latin-1' encoding.")
        print("The file's encoding is not 'utf-8', 'windows-1252', or 'latin-1'.")
        print("We may need to try 'cp1250' or 'iso-8859-15' next.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    process_medicine_data()



