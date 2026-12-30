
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


def process_files(input_files, sequence_type):
    """
    Process multiple FASTA files and analyze their sequences.

    Parameters:
        input_files: List of FASTA file paths.
        sequence_type: Type of sequences (dna, rna, or protein).

    Returns:
        Tuple containing:
            all_results: List of sequence analysis dictionaries.
            files_processed: Number of successfully read files.
            files_skipped: Number of files that could not be read.
            sequences_processed: Number of successfully analyzed sequences.
            sequences_skipped: Number of invalid or unprocessable sequences.
    """

    all_results = []

    files_processed = 0
    files_skipped = 0

    sequences_processed = 0
    sequences_skipped = 0

    # Process each input file
    for file_path in input_files:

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
                sequence_type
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
                    sequence_type
                )

                # Add identifying information
                result["file"] = str(file_path)
                result["id"] = record.id
                result["sequence_type"] = sequence_type

                all_results.append(result)
                sequences_processed += 1

            except (ValueError, TypeError) as error:
                logging.error(
                    f"Error analyzing {record.id} in {file_path}: {error}"
                )
                sequences_skipped += 1

    return (
        all_results,
        files_processed,
        files_skipped,
        sequences_processed,
        sequences_skipped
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

    # Process input files
    (
        all_results,
        files_processed,
        files_skipped,
        sequences_processed,
        sequences_skipped
    ) = process_files(
        args.input_files,
        args.type
    )

    # Export results
    if all_results:

        try:
            export_results(all_results, args.output)
            logging.info(f"Results exported to {args.output}")

        except (PermissionError, OSError, ValueError) as error:
            logging.error(f"Error exporting results: {error}")

    else:
        logging.warning("No valid sequences found. No CSV was exported.")

    # Display processing summary
    logging.info("Processing complete.")

    print("\n--- Processing Summary ---")

    print(f"Files processed: {files_processed}")
    print(f"Files skipped: {files_skipped}")

    print(f"Sequences processed: {sequences_processed}")
    print(f"Sequences skipped: {sequences_skipped}")


if __name__ == "__main__":
    main()
