"""Minimal sequence object with the translation behavior used by this app."""


_CODON_TABLE = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
    "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
    "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
    "GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}


class Seq:
    """Store a nucleotide sequence and translate complete codons."""

    def __init__(self, data):
        self._data = str(data)

    def __str__(self):
        return self._data

    def __len__(self):
        return len(self._data)

    def translate(self, *, to_stop=False):
        """Translate DNA or RNA with the standard genetic code.

        Unknown or ambiguous codons become ``X``. A trailing incomplete
        codon raises ValueError, matching the strict behavior used here from
        Biopython's default translation mode.
        """
        sequence = self._data.upper().replace("U", "T")
        if len(sequence) % 3:
            raise ValueError("Sequence length is not a multiple of three.")

        amino_acids = []
        for offset in range(0, len(sequence), 3):
            codon = sequence[offset:offset + 3]
            amino_acid = _CODON_TABLE.get(codon, "X")
            if amino_acid == "*" and to_stop:
                break
            amino_acids.append(amino_acid)
        return Seq("".join(amino_acids))
