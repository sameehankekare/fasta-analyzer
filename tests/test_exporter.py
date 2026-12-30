import pytest
import pandas as pd

from fasta_analyzer.exporter import export_results


def test_export_results(tmp_path):

    results = [
        {
            "id": "sequence_1",
            "sequence_type": "dna",
            "length": 100,
            "gc_content": 50.0
        },
        {
            "id": "sequence_2",
            "sequence_type": "protein",
            "length": 75,
            "gc_content": None
        }
    ]

    output_path = tmp_path / "results.csv"

    export_results(results, output_path)

    assert output_path.exists()

    dataframe = pd.read_csv(output_path)

    assert len(dataframe) == 2
    assert dataframe.loc[0, "id"] == "sequence_1"
    assert dataframe.loc[1, "id"] == "sequence_2"

def test_export_creates_directory(tmp_path):

    results = [
        {
            "id": "sequence_1",
            "length": 100
        }
    ]

    output_path = tmp_path / "new_folder" / "results.csv"

    export_results(results, output_path)

    assert output_path.exists()


def test_export_empty_results(tmp_path):

    output_path = tmp_path / "results.csv"

    with pytest.raises(ValueError):
        export_results([], output_path)

def test_export_mixed_sequence_types(tmp_path):

    results = [
        {
            "id": "dna_1",
            "sequence_type": "dna",
            "length": 100,
            "gc_content": 50.0,
            "A": 25,
            "T": 25,
            "C": 25,
            "G": 25
        },
        {
            "id": "rna_1",
            "sequence_type": "rna",
            "length": 100,
            "gc_content": 40.0,
            "A": 30,
            "U": 30,
            "C": 20,
            "G": 20
        },
        {
            "id": "protein_1",
            "sequence_type": "protein",
            "length": 100,
            "A": 5,
            "C": 3,
            "D": 7
        }
    ]

    output_path = tmp_path / "mixed_results.csv"

    export_results(results, output_path)

    dataframe = pd.read_csv(output_path)

    assert len(dataframe) == 3

    assert dataframe.loc[0, "sequence_type"] == "dna"
    assert dataframe.loc[1, "sequence_type"] == "rna"
    assert dataframe.loc[2, "sequence_type"] == "protein"

    assert pd.isna(dataframe.loc[2, "gc_content"])