DNA_ALPHABET = set("ACGTRYSWKMBDHVN-")

RNA_ALPHABET = set("ACGURYSWKMBDHVN-")

PROTEIN_ALPHABET = set("ACDEFGHIKLMNPQRSTVWYBXZJUO-")

def validate_sequence(sequence, sequence_type):
    sequence = str(sequence).upper()

    alphabets = {
        "dna": DNA_ALPHABET,
        "rna": RNA_ALPHABET,
        "protein": PROTEIN_ALPHABET
    }

    if sequence_type not in alphabets:
        return False, "Unsupported sequence type: {}. Supported types are: {}".format(sequence_type, ", ".join(alphabets.keys()))
    
    if not sequence: 
        return False, "Sequence is empty."

    invalid_chars = set(sequence) - alphabets[sequence_type]

    if invalid_chars:
        return False, "Invalid characters found: {}".format(", ".join(invalid_chars))

    return True, "Sequence is valid."