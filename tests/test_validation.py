from fasta_analyzer.validation import validate_dna_sequence


def test_valid_sequence():
    valid, message = validate_dna_sequence("ATGC")
    assert valid is True


def test_ambiguous_sequence():
    valid, message = validate_dna_sequence("ATGCN")
    assert valid is True


def test_invalid_sequence():
    valid, message = validate_dna_sequence("ATGX")
    assert valid is False


def test_empty_sequence():
    valid, message = validate_dna_sequence("")
    assert valid is False