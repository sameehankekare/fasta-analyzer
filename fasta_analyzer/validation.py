DNA_ALPHABET = set("ACGTRYSWKMBDHVN-")

def validate_dna_sequence(sequence):
    sequence = str(sequence).upper()

    if not sequence: 
        return False, "Sequence is empty."

    invalid_bases = set(sequence) - DNA_ALPHABET

    if invalid_bases:
        return False, "Invalid characters found: {}".format(", ".join(invalid_bases))

    return True, "Sequence is valid."