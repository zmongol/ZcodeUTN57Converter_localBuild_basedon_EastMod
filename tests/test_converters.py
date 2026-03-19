from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.utn57_to_zcode import UTN57ToZcodeConverter
from src.zcode_to_utn57 import ZcodeToUTN57Converter


class ConverterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mapping_path = ROOT / "data" / "appendix2_mapping.json"
        if not cls.mapping_path.exists():
            raise unittest.SkipTest("Mapping file not generated yet.")

        payload = json.loads(cls.mapping_path.read_text(encoding="utf-8"))
        cls.entries = payload.get("entries", [])
        cls.usable = [
            e
            for e in cls.entries
            if e.get("legacy_sequence") and e.get("zcode_sequence")
        ]

        cls.forward = UTN57ToZcodeConverter(cls.mapping_path)
        cls.reverse = ZcodeToUTN57Converter(cls.mapping_path)

        forward_map: dict[tuple[str, ...], set[str]] = {}
        reverse_map: dict[tuple[str, ...], set[tuple[str, ...]]] = {}
        for row in cls.usable:
            lkey = tuple(row["legacy_sequence"])
            zkey = tuple(row["zcode_sequence"])
            zstr = "".join(row["zcode_sequence"])
            forward_map.setdefault(lkey, set()).add(zstr)
            reverse_map.setdefault(zkey, set()).add(lkey)

        cls.unambiguous_rows = [
            row
            for row in cls.usable
            if len(forward_map[tuple(row["legacy_sequence"])]) == 1
            and len(reverse_map[tuple(row["zcode_sequence"])]) == 1
            and len(row["legacy_sequence"]) <= 4
            and len(row["zcode_sequence"]) <= 4
        ]

    @staticmethod
    def tokens_to_text(tokens: list[str]) -> str:
        return "".join(chr(int(tok[2:], 16)) for tok in tokens)

    def test_mapping_has_usable_rows(self) -> None:
        self.assertGreater(len(self.usable), 0, "Expected at least one usable mapping row.")

    def test_forward_known_unambiguous_rows(self) -> None:
        sample = self.unambiguous_rows[:25]
        self.assertGreater(len(sample), 0, "Need unambiguous rows for strict conversion tests.")

        for row in sample:
            utn = self.tokens_to_text(row["legacy_sequence"])
            expected_z = "".join(row["zcode_sequence"])
            result = self.forward.convert(utn)
            self.assertEqual(result.output, expected_z, msg=f"row_id={row.get('row_id')}")

    def test_round_trip_unambiguous_rows(self) -> None:
        sample = self.unambiguous_rows[:25]
        self.assertGreater(len(sample), 0, "Need unambiguous rows for strict round-trip tests.")

        for row in sample:
            utn = self.tokens_to_text(row["legacy_sequence"])
            z_expected = "".join(row["zcode_sequence"])

            z = self.forward.convert(utn).output
            self.assertEqual(z, z_expected)

            utn_back = self.reverse.convert(z).output
            self.assertEqual(utn_back, utn, msg=f"row_id={row.get('row_id')}")

    def test_concat_round_trip_stability(self) -> None:
        sample = self.unambiguous_rows[:10]
        self.assertGreater(len(sample), 0, "Need unambiguous rows for concat round-trip tests.")

        utn_text = " ".join(self.tokens_to_text(row["legacy_sequence"]) for row in sample)
        z = self.forward.convert(utn_text).output
        utn_back = self.reverse.convert(z).output
        z_back = self.forward.convert(utn_back).output
        self.assertEqual(z_back, z)

    def test_ambiguity_report_shape(self) -> None:
        f_report = self.forward.ambiguity_report()
        r_report = self.reverse.ambiguity_report()

        self.assertIn("ambiguous_count", f_report)
        self.assertIn("ambiguous_sequences", f_report)
        self.assertGreaterEqual(f_report["ambiguous_count"], 0)

        self.assertIn("ambiguous_count", r_report)
        self.assertIn("ambiguous_sequences", r_report)
        self.assertGreaterEqual(r_report["ambiguous_count"], 0)


if __name__ == "__main__":
    unittest.main()
