
from main import process_files


def test_multiple_input_files(tmp_path):

    # Create two temporary FASTA files
    file1 = tmp_path / "sample1.fasta"
    file2 = tmp_path / "sample2.fasta"

    file1.write_text(">seq1\nATGC\n")
    file2.write_text(">seq2\nAAGC\n")

    results, files_processed, files_skipped, sequences_processed, sequences_skipped = (
        process_files([file1, file2], "dna")
    )

    assert files_processed == 2
    assert files_skipped == 0
    assert sequences_processed == 2
    assert sequences_skipped == 0

    assert len(results) == 2
    assert results[0]["id"] == "seq1"
    assert results[1]["id"] == "seq2"


def test_missing_input_file(tmp_path):

    missing_file = tmp_path / "missing.fasta"

    results, files_processed, files_skipped, sequences_processed, sequences_skipped = (
        process_files([missing_file], "dna")
    )

    assert files_processed == 0
    assert files_skipped == 1
    assert sequences_processed == 0
    assert sequences_skipped == 0
    assert results == []


def test_invalid_sequence(tmp_path):

    file1 = tmp_path / "invalid.fasta"

    file1.write_text(
        ">valid_sequence\nATGC\n"
        ">invalid_sequence\nATGX\n"
    )

    results, files_processed, files_skipped, sequences_processed, sequences_skipped = (
        process_files([file1], "dna")
    )

    assert files_processed == 1
    assert files_skipped == 0
    assert sequences_processed == 1
    assert sequences_skipped == 1

    assert len(results) == 1
    assert results[0]["id"] == "valid_sequence"

def test_missing_input_file(tmp_path):

    missing_file = tmp_path / "missing.fasta"

    results, files_processed, files_skipped, sequences_processed, sequences_skipped = (
        process_files([missing_file], "dna")
    )

    assert files_processed == 0
    assert files_skipped == 1
    assert sequences_processed == 0
    assert sequences_skipped == 0
    assert results == []
