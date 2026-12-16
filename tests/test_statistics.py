from fasta_analyzer.statistics import (
    calculate_length,
    calculate_gc_content,
    calculate_base_frequencies,
    count_ambiguous_bases
)


def test_calculate_length():
    assert calculate_length("ATGC") == 4


def test_calculate_gc_content():
    assert calculate_gc_content("ATGC") == 50.0


def test_gc_content_with_ambiguous_bases():
    assert calculate_gc_content("ATGCNN") == 50.0


def test_gc_content_without_known_bases():
    assert calculate_gc_content("NNNN") is None


def test_base_frequencies():
    assert calculate_base_frequencies("ATGCC") == {
        "A": 1,
        "T": 1,
        "C": 2,
        "G": 1
    }


def test_count_ambiguous_bases():
    assert count_ambiguous_bases("ATGCNN") == 2