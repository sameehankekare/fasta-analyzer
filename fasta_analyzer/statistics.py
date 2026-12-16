def calculate_length(sequence): 
    return len(sequence)

def calculate_gc_content(sequence):
    if not sequence:
        raise ValueError("The sequence is empty.")

    valid_bases = [base for base in sequence if base in "ATGCatgc"]

    if not valid_bases:
        return None
    
    gc_count = sum(1 for base in valid_bases if base in "GCgc")
    return (gc_count / len(valid_bases)) * 100

def calculate_base_frequencies(sequence): 
    sequence = str(sequence).upper()

    return {
        base: sequence.count(base) 
        for base in ["A", "T", "G", "C"]
    }

def count_ambiguous_bases(sequence):
    sequence = str(sequence).upper()

    return sum(1 for base in sequence if base not in "ATGC")

def analyze_sequence(sequence): 
    return {
        "length": calculate_length(sequence),
        "gc_content": calculate_gc_content(sequence),
        "ambiguous_bases": count_ambiguous_bases(sequence), 
        **calculate_base_frequencies(sequence)
    }
