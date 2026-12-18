import argparse 

from fasta_analyzer.parser import read_fasta
from fasta_analyzer.statistics import analyze_sequence 
from fasta_analyzer.validation import validate_sequence
from fasta_analyzer.exporter import export_results

def main():
    parser = argparse.ArgumentParser(
        description = "Analyze DNA sequences from a FASTA file and export the results to a CSV file."
    )

    parser.add_argument("input_files", nargs="+", help="Input FASTA file path(s).")

    all_results = []

    for file_path in parser.parse_args().input_files: 
        try:
            records = read_fasta(file_path)
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            continue

        for record in records: 
            sequence = str(record.seq)
            sequence_type = "dna"  # Assuming DNA sequences for this example

            is_valid, validation_message = validate_sequence(sequence, sequence_type)

            if not is_valid:
                print(f"Validation failed for {record.id} in {file_path}: {validation_message}")
                continue

            try:
                result = analyze_sequence(sequence, sequence_type)
                result["file"] = file_path
                result["id"] = record.id
                all_results.append(result)
            except Exception as e:
                print(f"Error analyzing {record.id} in {file_path}: {e}")

    parser.add_argument(
        "-o", "--output", 
        default="output/results.csv", 
        help="Output CSV file path (default: results.csv)."
    )