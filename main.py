import argparse
import logging

from fasta_analyzer.parser import read_fasta
from fasta_analyzer.statistics import analyze_sequence
from fasta_analyzer.validation import validate_sequence
from fasta_analyzer.exporter import export_results


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def main():

    # Set up command-line arguments
    parser = argparse.ArgumentParser(
        description="Analyze DNA, RNA, or protein sequences from FASTA files."
    )

    parser.add_argument(
        "input_files",
        nargs="+",
        help="Input FASTA file path(s)."
    )

    parser.add_argument(
        "-t", "--type",
        choices=["dna", "rna", "protein"],
        default="dna",
        help="Sequence type (default: dna)."
    )

    parser.add_argument(
        "-o", "--output",
        default="output/results.csv",
        help="Output CSV file path."
    )

    args = parser.parse_args()

    # Store results and initialize counters
    all_results = []

    files_processed = 0
    files_skipped = 0

    sequences_processed = 0
    sequences_skipped = 0

    # Process each input file
    for file_path in args.input_files:

        logging.info(f"Processing {file_path}")

        try:
            records = read_fasta(file_path)

        except FileNotFoundError as error:
            logging.error(str(error))
            files_skipped += 1
            continue

        except PermissionError:
            logging.error(f"Permission denied: {file_path}")
            files_skipped += 1
            continue

        except (ValueError, OSError) as error:
            logging.error(f"Unable to process {file_path}: {error}")
            files_skipped += 1
            continue

        files_processed += 1

        # Process each sequence in the file
        for record in records:

            sequence = str(record.seq)

            is_valid, message = validate_sequence(
                sequence,
                args.type
            )

            if not is_valid:
                logging.warning(
                    f"Invalid sequence {record.id} in {file_path}: {message}"
                )
                sequences_skipped += 1
                continue

            try:
                result = analyze_sequence(
                    sequence,
                    args.type
                )

                # Add identifying information to the results
                result["file"] = file_path
                result["id"] = record.id
                result["sequence_type"] = args.type

                all_results.append(result)
                sequences_processed += 1

            except (ValueError, TypeError) as error:
                logging.error(
                    f"Error analyzing {record.id} in {file_path}: {error}"
                )
                sequences_skipped += 1

    # Export results
    if all_results:

        try:
            export_results(all_results, args.output)
            logging.info(f"Results exported to {args.output}")

        except (PermissionError, OSError) as error:
            logging.error(f"Error exporting results: {error}")

    else:
        logging.warning("No valid sequences were found. No CSV was exported.")

    # Display processing summary
    logging.info("Processing complete.")

    print("\n--- Processing Summary ---")

    print(f"Files processed: {files_processed}")
    print(f"Files skipped: {files_skipped}")

    print(f"Sequences processed: {sequences_processed}")
    print(f"Sequences skipped: {sequences_skipped}")


if __name__ == "__main__":
    main()