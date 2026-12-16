from Bio import SeqIO 

def read_fasta(file_path): 

    records = list(SeqIO.parse(file_path, "fasta"))

    if not records: 
        raise ValueError("No records found in the FASTA file.")

    return records