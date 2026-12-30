import pytest

from fasta_analyzer.validation import validate_sequence


def test_valid_dna():
    valid, message = validate_sequence("ATGC", "dna")

    assert valid is True


def test_valid_rna():
    valid, message = validate_sequence("AUGC", "rna")

    assert valid is True


def test_valid_protein():
    valid, message = validate_sequence("ACDEFG", "protein")

    assert valid is True


def test_empty_sequence():
    valid, message = validate_sequence("", "dna")

    assert valid is False


def test_invalid_dna():
    valid, message = validate_sequence("ATGX", "dna")

    assert valid is False


def test_unsupported_sequence_type():
    valid, message = validate_sequence("ATGC", "unknown")

    assert valid is False