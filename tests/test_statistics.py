from fasta_analyzer.statistics import (
    calculate_gc_content,
    calculate_dna_frequencies,
    calculate_rna_frequencies,
    calculate_amino_acid_frequencies,
    analyze_sequence
)


def test_rna_gc_content():

    result = calculate_gc_content("AUGCGC")

    assert result == 66.66666666666666


def test_amino_acid_frequencies():

    result = calculate_amino_acid_frequencies("AACCDE")

    assert result["A"] == 2
    assert result["C"] == 2
    assert result["D"] == 1
    assert result["E"] == 1


def test_analyze_protein():

    result = analyze_sequence("AACCDE", "protein")

    assert result["length"] == 6
    assert result["frequencies"]["A"] == 2
    assert result["frequencies"]["C"] == 2
    assert result["frequencies"]["D"] == 1
    assert result["frequencies"]["E"] == 1