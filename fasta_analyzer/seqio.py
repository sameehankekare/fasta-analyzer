"""Small, dependency-free FASTA reader for the analyzer.

This module implements the part of Biopython's SeqIO interface used by this
project: ``parse(source, "fasta")`` yielding records with ``id`` and ``seq``.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Iterator, TextIO, Union


@dataclass(frozen=True)
class SequenceRecord:
    """A parsed FASTA record."""

    id: str
    description: str
    seq: str


Source = Union[str, Path, TextIO]


def parse(source: Source, format: str) -> Iterator[SequenceRecord]:
    """Yield sequence records from a FASTA file or open text handle.

    FASTA headers begin with ``>``. The record ID is the first whitespace
    separated token in the header, and sequence lines are joined together
    with whitespace removed.
    """
    if format.lower() != "fasta":
        raise ValueError(f"Unsupported sequence format: {format!r}")

    if hasattr(source, "read"):
        yield from _parse_lines(source)  # type: ignore[arg-type]
        return

    with Path(source).open("r", encoding="utf-8") as handle:
        yield from _parse_lines(handle)


def _parse_lines(lines: Iterable[str]) -> Iterator[SequenceRecord]:
    description = None
    sequence_parts = []

    for line_number, line in enumerate(lines, start=1):
        line = line.rstrip("\r\n")
        if line.startswith(">"):
            if description is not None:
                yield _record(description, sequence_parts)
            description = line[1:].strip()
            sequence_parts = []
        elif description is None:
            if line.strip():
                raise ValueError(
                    f"Sequence data found before the first FASTA header on line {line_number}."
                )
        else:
            sequence_parts.append("".join(line.split()))

    if description is not None:
        yield _record(description, sequence_parts)


def _record(description: str, sequence_parts: list[str]) -> SequenceRecord:
    record_id = description.split(maxsplit=1)[0] if description else ""
    return SequenceRecord(
        id=record_id,
        description=description,
        seq="".join(sequence_parts),
    )
