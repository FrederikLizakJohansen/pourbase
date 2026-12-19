"""Build the table ``element_production`` in the database from its source files.

    python scripts/add_element_production.py [--apply] [--dataset-version 1.1.0]

Every ``data/production/element-production-<year>.csv`` becomes the rows of its production year.
A new year is a new source file; rerunning the script rebuilds the table with every year. The
table is separate from the thermochemical evidence and no calculation reads it.

Without ``--apply`` the new database is written next to the bundled one and checked, and the
bundled database is left unchanged. ``--dataset-version`` also sets the dataset version, for a
release that changes the table.
"""

from __future__ import annotations

import argparse
import shutil
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pourbase.production import COLUMNS, FILE_PATTERN, VALUE_BASES, load_element_production  # noqa: E402

DATABASE = ROOT / "src" / "pourbase" / "data" / "pourbase.sqlite"
SOURCES = ROOT / "data" / "production"

SCHEMA = f"""CREATE TABLE element_production (
    atomic_number INTEGER NOT NULL REFERENCES element_coverage(atomic_number),
    symbol TEXT NOT NULL,
    production_year INTEGER NOT NULL,
    production_t_per_year REAL CHECK(production_t_per_year IS NULL OR production_t_per_year > 0),
    range_low_t_per_year REAL,
    range_high_t_per_year REAL,
    reference_year INTEGER,
    measured_as TEXT,
    value_basis TEXT NOT NULL CHECK(value_basis IN ({", ".join(f"'{basis}'" for basis in VALUE_BASES)})),
    source_value REAL,
    source_unit TEXT,
    conversion_factor REAL,
    source_citation TEXT,
    source_url TEXT,
    source_locator TEXT,
    reuse_basis TEXT,
    notes TEXT,
    PRIMARY KEY (atomic_number, production_year),
    CHECK((production_t_per_year IS NULL) = (value_basis = 'gap')),
    CHECK(production_t_per_year IS NULL OR (source_citation IS NOT NULL AND source_url IS NOT NULL
          AND source_locator IS NOT NULL AND reuse_basis IS NOT NULL))
)"""


def read_sources() -> list[tuple]:
    paths = sorted(path for path in SOURCES.iterdir() if FILE_PATTERN.fullmatch(path.name))
    if not paths:
        raise SystemExit(f"No element-production-<year>.csv in {SOURCES}")
    rows = []
    for path in paths:
        rows += [tuple(getattr(record, column) for column in COLUMNS) for record in load_element_production(path)]
    return rows


def migrate(source: Path, target: Path, rows: list[tuple], dataset_version: str | None) -> None:
    shutil.copyfile(source, target)
    with closing(sqlite3.connect(target)) as connection, connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("DROP TABLE IF EXISTS element_production")
        connection.execute(SCHEMA)
        connection.executemany(f"INSERT INTO element_production ({', '.join(COLUMNS)}) "
                               f"VALUES ({', '.join('?' * len(COLUMNS))})", rows)
        if dataset_version:
            connection.execute("UPDATE metadata SET value = ? WHERE key = 'dataset_version'", (dataset_version,))
    with closing(sqlite3.connect(target)) as connection:
        connection.execute("VACUUM")


def check(path: Path) -> None:
    with closing(sqlite3.connect(path)) as connection:
        elements = connection.execute("SELECT atomic_number, symbol FROM element_coverage ORDER BY atomic_number").fetchall()
        years = [year for (year,) in connection.execute(
            "SELECT DISTINCT production_year FROM element_production ORDER BY production_year")]
        for year in years:
            stored = connection.execute("SELECT atomic_number, symbol FROM element_production WHERE production_year = ? "
                                        "ORDER BY atomic_number", (year,)).fetchall()
            if stored != elements:
                raise SystemExit(f"element_production {year} does not match element_coverage")
            values = connection.execute("SELECT count(production_t_per_year) FROM element_production "
                                        "WHERE production_year = ?", (year,)).fetchone()[0]
            print(f"{year}: {len(stored)} rows, {values} values, {len(stored) - values} gaps")
        if problems := connection.execute("PRAGMA foreign_key_check").fetchall():
            raise SystemExit(f"Foreign-key problems: {problems[:5]}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the table element_production from its source files.")
    parser.add_argument("--apply", action="store_true", help="replace the bundled database")
    parser.add_argument("--dataset-version", help="also set the dataset version")
    args = parser.parse_args()
    target = DATABASE.with_suffix(".production.sqlite")
    migrate(DATABASE, target, read_sources(), args.dataset_version)
    check(target)
    if args.apply:
        target.replace(DATABASE)
        print(f"applied to {DATABASE}")
    else:
        print(f"checked; new file at {target}")


if __name__ == "__main__":
    main()
