def calculate_length(sequence): 
    return len(sequence)

def calculate_gc_content(sequence):
    if not sequence:
        raise ValueError("The sequence is empty.")

    valid_bases = [base for base in sequence if base in "ATUGCatugc"]

    if not valid_bases:
        return None
    
    gc_count = sum(1 for base in valid_bases if base in "GCgc")
    return (gc_count / len(valid_bases)) * 100

def calculate_dna_frequencies(sequence): 
    sequence = str(sequence).upper()

    return {
        base: sequence.count(base) 
        for base in ["A", "T", "G", "C"]
    }

def calculate_rna_frequencies(sequence):
    sequence = str(sequence).upper()

    return {
        base: sequence.count(base) 
        for base in ["A", "U", "G", "C"]
    }

def count_ambiguous_bases(sequence):
    sequence = str(sequence).upper()

    return sum(1 for base in sequence if base not in "ATGC")

def translate_dna_to_protein(dna_sequence):
    from Bio.Seq import Seq

    dna_seq = Seq(dna_sequence)
    protein_seq = dna_seq.translate(to_stop=True)
    return str(protein_seq)

def translate_rna_to_protein(rna_sequence):
    from Bio.Seq import Seq

    rna_seq = Seq(rna_sequence)
    protein_seq = rna_seq.translate(to_stop=True)
    return str(protein_seq)

def calculate_amino_acid_frequencies(sequence):
    sequence = str(sequence).upper()

    amino_acids = "ACDEFGHIKLMNPQRSTVWY"
    return {
        aa: sequence.count(aa) 
        for aa in amino_acids
    }

def analyze_sequence(sequence, sequence_type): 
    if not sequence:
        raise ValueError("The sequence is empty.")

    if sequence_type == "dna":
        length = calculate_length(sequence)
        gc_content = calculate_gc_content(sequence)
        frequencies = calculate_dna_frequencies(sequence)
        ambiguous_count = count_ambiguous_bases(sequence)
        protein_sequence = translate_dna_to_protein(sequence)
        protein_frequencies = calculate_amino_acid_frequencies(protein_sequence)

        return {
            "length": length,
            "gc_content": gc_content,
            "frequencies": frequencies,
            "ambiguous_count": ambiguous_count,
            "protein_sequence": protein_sequence,
            "protein_frequencies": protein_frequencies
        }

    elif sequence_type == "rna":
        length = calculate_length(sequence)
        gc_content = calculate_gc_content(sequence)
        frequencies = calculate_rna_frequencies(sequence)
        ambiguous_count = count_ambiguous_bases(sequence)
        protein_sequence = translate_rna_to_protein(sequence)
        protein_frequencies = calculate_amino_acid_frequencies(protein_sequence)

        return {
            "length": length,
            "gc_content": gc_content,
            "frequencies": frequencies,
            "ambiguous_count": ambiguous_count,
            "protein_sequence": protein_sequence,
            "protein_frequencies": protein_frequencies
        }

    elif sequence_type == "protein":
        length = calculate_length(sequence)
        frequencies = calculate_amino_acid_frequencies(sequence)

        return {
            "length": length,
            "frequencies": frequencies
        }