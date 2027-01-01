# FASTA Analyzer

A small Python command-line tool for quality-checking and summarizing DNA, RNA, and protein sequences from FASTA files. It reads one or more files, validates each record against a sequence-type alphabet, calculates sequence statistics, and writes the results to CSV.

This project was built to practice core computational biology workflows: parsing biological sequence data, validating symbols, computing composition statistics, translating coding sequences, and producing tabular results for downstream inspection.

## Features

- Reads FASTA files with multiple records and multiline sequence data.
- Processes multiple input files in one run.
- Validates DNA, RNA, and protein alphabets, including commonly used ambiguity symbols and gaps.
- Reports sequence length and nucleotide or amino-acid counts.
- For DNA and RNA, reports GC content, ambiguous-base count, and a translated protein sequence with amino-acid counts.
- Skips invalid or unreadable records/files, logs the reason, and prints a processing summary.
- Uses project-local FASTA parsing and sequence translation implementations.

## Requirements

- Python 3.10 or newer
- Packages listed in `requirements.txt`

Set up an environment and install the listed packages:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

Analyze one file as DNA (the default):

```bash
python main.py examples/dna.fasta
```

Select RNA or protein analysis and choose an output path:

```bash
python main.py examples/rna.fasta --type rna --output output/rna_summary.csv
python main.py examples/proteins.fasta --type protein --output output/protein_summary.csv
```

Pass multiple files to combine their records in the output:

```bash
python main.py examples/dna.fasta another_dna.fasta --type dna --output output/dna_summary.csv
```

The default output path is `output/results.csv`. The output directory is created when needed. If no valid records are found, the program prints a summary and does not write a CSV.

## Input format

Use standard FASTA headers beginning with `>` followed by a record identifier. Sequence lines may wrap across multiple lines.

```text
>sample_01 example coding sequence
ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG
>sample_02
ATGAAATAG
```

## Output

Each CSV row represents one valid sequence and includes `file`, `id`, and `sequence_type` columns. DNA and RNA rows also include `length`, `gc_content`, `frequencies`, `ambiguous_count`, `protein_sequence`, and `protein_frequencies`. Protein rows include `length` and `frequencies` in addition to the identifying columns. The frequency fields are dictionaries written as CSV cell values.

GC content is calculated from unambiguous A, T/U, G, and C bases only. Translation uses the standard genetic code; stop codons end the reported protein when `to_stop` behavior is enabled, ambiguous codons translate to `X`, and an incomplete final codon is treated as an analysis error for that record.

## Project layout

```text
fasta_analyzer/
  exporter.py    CSV output
  parser.py      FASTA file checks and loading
  seqio.py       Local FASTA parser and sequence record type
  seq.py         Local sequence object and translation
  statistics.py  Sequence statistics and translation helpers
  validation.py  DNA, RNA, and protein alphabet checks
main.py          Command-line interface and file processing
tests/           Unit tests
```

## Tests

Run the test suite with:

```bash
pytest
```

## Scope

This is an educational analysis utility, not a clinical or research-grade validation pipeline. Translation currently supports the standard genetic code and does not expose alternate genetic codes, reading-frame selection, reverse-complement translation, or biological metadata beyond the FASTA identifier and description.
