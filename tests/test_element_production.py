"""Element production: one row per element and production year, cited values and explicit gaps."""

from contextlib import closing
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest

from support import ROOT
import pourbase as pb
from pourbase.production import FILE_COLUMNS

SOURCE = ROOT / "data/production/element-production-2025.csv"
REUSE_BASES = {"U.S. public domain", "U.S. public domain; data release marked CC0 1.0"}
WITHHELD = {"H", "B", "O", "Ne", "Ar", "Sc", "Ge", "Kr", "Rb", "Xe", "Cs", "La", "Ce", "Pr", "Nd", "Sm", "Eu", "Gd",
            "Tb", "Dy", "Ho", "Er", "Tm", "Yb", "Lu", "Hf", "Os", "U"}


class ElementProductionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.database = pb.ThermodynamicDatabase.bundled()
        cls.records = cls.database.element_production(2025)
        cls.by_symbol = {record.symbol: record for record in cls.records}

    def test_the_latest_year_is_the_default(self) -> None:
        self.assertIn(2025, self.database.production_years())
        self.assertEqual(self.database.element_production(),
                         self.database.element_production(self.database.production_years()[-1]))
        with self.assertRaises(ValueError):
            self.database.element_production(1900)

    def test_one_row_for_every_element(self) -> None:
        self.assertEqual([(record.atomic_number, record.symbol) for record in self.records],
                         [(row["atomic_number"], row["symbol"]) for row in self.database.element_coverage()])
        self.assertEqual({record.production_year for record in self.records}, {2025})
        self.assertEqual(sum(not record.is_gap for record in self.records), 54)

    def test_the_table_matches_its_source_file(self) -> None:
        self.assertEqual(pb.load_element_production(SOURCE), self.records)

    def test_every_value_is_cited_from_usgs_without_conditions(self) -> None:
        for record in self.records:
            if record.is_gap:
                continue
            with self.subTest(symbol=record.symbol):
                self.assertIn("U.S. Geological Survey", str(record.source_citation))
                self.assertTrue(str(record.source_url).startswith("https://"))
                self.assertTrue(record.source_locator)
                self.assertIn(str(record.reuse_basis), REUSE_BASES)
                self.assertIsNotNone(record.reference_year)

    def test_gaps_are_explicit_and_carry_no_value(self) -> None:
        for record in self.records:
            if record.value_basis != "gap":
                continue
            with self.subTest(symbol=record.symbol):
                self.assertTrue(record.is_gap)
                self.assertIsNone(record.source_citation)
                self.assertTrue(record.notes)

    def test_values_with_redistribution_conditions_stay_withheld(self) -> None:
        for symbol in WITHHELD:
            with self.subTest(symbol=symbol):
                self.assertEqual(self.by_symbol[symbol].value_basis, "gap")
                self.assertTrue(str(self.by_symbol[symbol].notes).startswith("Withheld"))

    def test_value_bases_separate_assumptions(self) -> None:
        def having(basis):
            return {symbol for symbol, record in self.by_symbol.items() if record.value_basis == basis}

        self.assertEqual(having("proxy"), {"C", "Na", "Cl", "Ca"})
        self.assertEqual(having("assumed"), {"F", "P", "Cr", "Y", "Ba"})
        self.assertEqual(having("modelled"), {"Ru", "Rh", "Ir"})
        self.assertEqual(sum(record.without_assumptions for record in self.records), 42)

    def test_released_values(self) -> None:
        expected = {"Fe": 1_600_000_000, "Au": 3_300, "Pt": 170, "Rh": 21, "Ru": 27, "Ir": 6.5, "C": 1_800_000}
        for symbol, value in expected.items():
            with self.subTest(symbol=symbol):
                self.assertEqual(self.by_symbol[symbol].production_t_per_year, value)
        self.assertEqual(self.by_symbol["Tl"].reference_year, 2023)

    def test_a_new_source_file_is_checked_when_loaded(self) -> None:
        lines = SOURCE.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0].replace('"', "").split(","), list(FILE_COLUMNS))
        iron = next(index for index, line in enumerate(lines) if line.startswith('"26","Fe"'))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "element-production-2026.csv"
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            self.assertEqual({record.production_year for record in pb.load_element_production(path)}, {2026})
            for broken in (lines[:iron] + lines[iron + 1:],  # an element missing
                           [line.replace('"reported"', '"measured"') if index == iron else line
                            for index, line in enumerate(lines)]):  # an unknown value basis
                path.write_text("\n".join(broken) + "\n", encoding="utf-8")
                with self.subTest(lines=len(broken)), self.assertRaises(ValueError):
                    pb.load_element_production(path)
            misnamed = Path(directory) / "production.csv"
            misnamed.write_text("\n".join(lines) + "\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                pb.load_element_production(misnamed)

    def test_a_database_without_the_table_opens_and_returns_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "without.sqlite"
            shutil.copyfile(self.database.path, path)
            with closing(sqlite3.connect(path)) as connection, connection:
                connection.execute("DROP TABLE element_production")
            database = pb.ThermodynamicDatabase(path)
            self.assertEqual((database.production_years(), database.element_production()), ((), ()))


if __name__ == "__main__":
    unittest.main()
