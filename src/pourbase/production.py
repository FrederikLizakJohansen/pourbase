"""Annual global production of the elements, one file for each production year.

Each year is a CSV file ``data/production/element-production-<year>.csv`` in the package, with one
row for every element: a production in metric tons per year with its source, or an explicit gap.
A new year is a new file; earlier years stay available. No calculation reads these values, and
they are separate from the thermochemistry database.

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
from functools import lru_cache
from importlib.resources import files
from pathlib import Path
from typing import Any

VALUE_BASES = ("reported", "converted", "assumed", "proxy", "modelled", "gap")
"""Every value of ``ElementProduction.value_basis``."""

FILE_PATTERN = re.compile(r"element-production-(\d{4})\.csv")


@dataclass(frozen=True)
class ElementProduction:
    """One element in one production year: a value with its source, or a gap."""

    atomic_number: int
    symbol: str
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


COLUMNS = tuple(field.name for field in fields(ElementProduction))
_INTEGERS = {"atomic_number", "reference_year"}
_REALS = {"production_t_per_year", "range_low_t_per_year", "range_high_t_per_year", "source_value",
          "conversion_factor"}


def _directory():
    return files("pourbase.data").joinpath("production")


def production_years() -> tuple[int, ...]:
    """The production years in the package, oldest first."""
    names = (entry.name for entry in _directory().iterdir())
    return tuple(sorted(int(match.group(1)) for name in names if (match := FILE_PATTERN.fullmatch(name))))


def element_production(year: int | None = None) -> tuple[ElementProduction, ...]:
    """Every element's production in ``year``, by atomic number; the latest year by default."""
    years = production_years()
    if not years:
        return ()
    year = years[-1] if year is None else year
    if year not in years:
        raise ValueError(f"no production data for {year}; available: {', '.join(map(str, years))}")
    return _load_year(year)


@lru_cache(maxsize=None)
def _load_year(year: int) -> tuple[ElementProduction, ...]:
    entry = _directory().joinpath(f"element-production-{year}.csv")
    return _parse(entry.read_text(encoding="utf-8").splitlines(), entry.name)


def load_element_production(path: str | Path) -> tuple[ElementProduction, ...]:
    """Read and check a production file in the package's format, for example a new year."""
    path = Path(path)
    return _parse(path.read_text(encoding="utf-8").splitlines(), path.name)


def _value(column: str, text: str) -> Any:
    if text == "":
        return None
    if column in _INTEGERS:
        return int(text)
    return float(text) if column in _REALS else text


def _parse(lines: list[str], name: str) -> tuple[ElementProduction, ...]:
    reader = csv.DictReader(lines)
    if tuple(reader.fieldnames or ()) != COLUMNS:
        raise ValueError(f"{name}: the columns must be {', '.join(COLUMNS)}")
    records = tuple(ElementProduction(**{column: _value(column, row[column]) for column in COLUMNS})
                    for row in reader)
    if [record.atomic_number for record in records] != list(range(1, 119)):
        raise ValueError(f"{name}: needs one row for each element, atomic numbers 1 to 118 in order")
    for record in records:
        problem = _problem(record)
        if problem:
            raise ValueError(f"{name}, {record.symbol}: {problem}")
    return records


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
