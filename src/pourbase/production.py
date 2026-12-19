"""Annual global production of the elements: the records of the table ``element_production``.

The table holds one row per element and production year: a production in metric tons per year
with its source, or an explicit gap. Each year is built from a source file
``data/production/element-production-<year>.csv`` by ``scripts/add_element_production.py``; a new
year adds rows and earlier years stay. No calculation reads these values.

The column ``value_basis`` says how a value was obtained:

``reported``
    the production of the element as published;
``converted``
    from a compound or ore by a fixed stoichiometric factor or a factor given by the source;
``assumed``
    converted with an additional assumption, such as an ore grade, a mineral purity or the
    midpoint of a range;
``proxy``
    the production of one commodity standing in for the element;
``modelled``
    estimated from related production figures;
``gap``
    no value; ``notes`` gives the reason.
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, fields
from pathlib import Path
from collections.abc import Mapping
from typing import Any

VALUE_BASES = ("reported", "converted", "assumed", "proxy", "modelled", "gap")
"""Every value of ``ElementProduction.value_basis``."""

FILE_PATTERN = re.compile(r"element-production-(\d{4})\.csv")
"""The name of a source file; the four digits are its production year."""


@dataclass(frozen=True)
class ElementProduction:
    """One element in one production year: a value with its source, or a gap."""

    atomic_number: int
    symbol: str
    production_year: int
    production_t_per_year: float | None
    range_low_t_per_year: float | None
    range_high_t_per_year: float | None
    reference_year: int | None
    measured_as: str | None
    value_basis: str
    source_value: float | None
    source_unit: str | None
    conversion_factor: float | None
    source_citation: str | None
    source_url: str | None
    source_locator: str | None
    reuse_basis: str | None
    notes: str | None

    @property
    def is_gap(self) -> bool:
        return self.production_t_per_year is None

    @property
    def without_assumptions(self) -> bool:
        """True for a reported value or a fixed conversion of one."""
        return self.value_basis in ("reported", "converted")

    @classmethod
    def from_row(cls, row: Mapping[str, Any]) -> ElementProduction:
        return cls(**{column: row[column] for column in COLUMNS})


COLUMNS = tuple(field.name for field in fields(ElementProduction))
"""The columns of ``element_production``, in order."""
FILE_COLUMNS = tuple(column for column in COLUMNS if column != "production_year")
"""The columns of a source file; its name gives the production year."""
_INTEGERS = {"atomic_number", "reference_year"}
_REALS = {"production_t_per_year", "range_low_t_per_year", "range_high_t_per_year", "source_value",
          "conversion_factor"}


def load_element_production(path: str | Path) -> tuple[ElementProduction, ...]:
    """Read and check a source file, ``element-production-<year>.csv``, for example a new year."""
    path = Path(path)
    match = FILE_PATTERN.fullmatch(path.name)
    if match is None:
        raise ValueError(f"{path.name}: the file name must be element-production-<year>.csv")
    year = int(match.group(1))
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != FILE_COLUMNS:
            raise ValueError(f"{path.name}: the columns must be {', '.join(FILE_COLUMNS)}")
        records = tuple(ElementProduction(production_year=year, **{column: _value(column, row[column])
                                                                   for column in FILE_COLUMNS})
                        for row in reader)
    if [record.atomic_number for record in records] != list(range(1, 119)):
        raise ValueError(f"{path.name}: needs one row for each element, atomic numbers 1 to 118 in order")
    for record in records:
        problem = _problem(record)
        if problem:
            raise ValueError(f"{path.name}, {record.symbol}: {problem}")
    return records


def _value(column: str, text: str) -> Any:
    if text == "":
        return None
    if column in _INTEGERS:
        return int(text)
    return float(text) if column in _REALS else text


def _problem(record: ElementProduction) -> str | None:
    if record.value_basis not in VALUE_BASES:
        return f"value_basis must be one of {', '.join(VALUE_BASES)}"
    if record.is_gap != (record.value_basis == "gap"):
        return "a gap has no value, and only a gap has none"
    if record.is_gap:
        return None if record.notes else "a gap needs the reason in notes"
    if record.production_t_per_year is not None and record.production_t_per_year <= 0:
        return "production must be positive"
    missing = [column for column in ("reference_year", "measured_as", "source_citation", "source_url",
                                     "source_locator", "reuse_basis") if getattr(record, column) is None]
    return f"a value needs {', '.join(missing)}" if missing else None
