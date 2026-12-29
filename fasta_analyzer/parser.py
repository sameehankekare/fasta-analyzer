from Bio import SeqIO 
from pathlib import Path

def read_fasta(file_path):
    file_path = Path(file_path) 

    if not file_path.exists(): 
        raise FileNotFoundError(f"The file {file_path} does not exist.")

    if not file_path.is_file(): 
        raise ValueError(f"The path {file_path} is not a file.")

    if file_path.stat().st_size == 0: 
        raise ValueError(f"The file {file_path} is empty.")

    records = list(SeqIO.parse(file_path, "fasta"))

    if not records: 
        raise ValueError("No records found in the FASTA file.")

    return records