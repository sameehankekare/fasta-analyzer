import argparse 

from fasta_analyzer.parser import read_fasta
from fasta_analyzer.statistics import analyze_sequence 
from fasta_analyzer.validation import validate_sequence
from fasta_analyzer.exporter import export_results

def main():
    parser = argparse.ArgumentParser(
        description = "Analyze DNA sequences from a FASTA file and export the results to a CSV file."
    )

    parser.add_argument("input", help="Input FASTA file path.")
    parser.add_argument(
        "-o", "--output", 
        default="output/results.csv", 
        help="Output CSV file path (default: results.csv)."
    )