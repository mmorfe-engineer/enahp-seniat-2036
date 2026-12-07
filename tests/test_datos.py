"""Comprueba el atlas público y, cuando está disponible, la fuente privada R2."""
import csv
import hashlib
import json
import os
import re
import unittest
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "site/datos"
CONTEXT = Path(os.environ.get("ENAHP_CONTEXT", ROOT.parent / "enahp-seniat-2036-context"))
PLAN = CONTEXT / "02_FUENTES_PRIVADAS/venezuela_renace_integral.txt"
AUDIT = CONTEXT / "03_BASE_WEB/evidencia/filas_fuente.json"
JSON_DIGEST = "085acae894a796a6453b39238861f7040a2e51f39ffe05f65d10913bd580f109"
CSV_DIGEST = "5877a2e8046b87c55903f34e181833d274cee2d5deecac26d8ecea66a7e84338"


def cells(line):
    return [cell.strip().strip("*").strip() for cell in line.strip().strip("|").split("|")]


def number(cell):
    value = cell.replace("%", "")
    if value.startswith("(") and value.endswith(")"):
        value = "-" + value[1:-1]
    return Decimal(value)


class AtlasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.series = json.loads((DATA / "series.json").read_text(), parse_float=Decimal)
        with (DATA / "series.csv").open(encoding="utf-8-sig", newline="") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_fixed_publication(self):
        for name, expected in (("series.csv", CSV_DIGEST), ("series.json", JSON_DIGEST)):
            self.assertEqual(hashlib.sha256((DATA / name).read_bytes()).hexdigest(), expected)

    def test_dual_representation(self):
        self.assertEqual(len(self.series), 18)
        self.assertEqual(len(self.rows), 304)
        self.assertEqual(sum(len(d["points"]) for d in self.series.values()), 304)
        self.assertEqual(Counter(r["naturaleza"] for r in self.rows),
                         {"Histórico": 88, "Estimación oficial": 18, "Proyección oficial": 198})
        keys = set()
        for row in self.rows:
            key, year = row["serie"], int(row["anio"])
            self.assertNotIn((key, year), keys)
            keys.add((key, year))
            d = self.series[key]
            self.assertEqual(dict(d["points"])[year], Decimal(row["valor"]))
            self.assertEqual((d["name"], d["unit"], d["original"]),
                             (row["indicador"], row["unidad"], row["fila_original"]))
            self.assertEqual((d["table"], d["page"], d["line"]),
                             tuple(int(row[k]) for k in ("tabla", "pagina", "linea_fuente_txt")))
            state = "Histórico" if year < 2025 else "Estimación oficial" if year == 2025 else "Proyección oficial"
            self.assertEqual(state, row["naturaleza"])
            expected_transform = "magnitud positiva" if key in {"imports", "non_oil_imports"} else "transcripción directa"
            self.assertEqual(expected_transform, row["transformacion"])
            self.assertEqual("directa" if expected_transform == "transcripción directa" else expected_transform, d["transform"])

    def test_original_document(self):
        if not (PLAN.exists() and AUDIT.exists()):
            if os.environ.get("ENAHP_CONTEXT"):
                self.fail("Falta el Plan o el registro de filas en ENAHP_CONTEXT")
            self.skipTest("La conciliación con fuentes privadas requiere ENAHP_CONTEXT")
        self.assertEqual(hashlib.sha256(PLAN.read_bytes()).hexdigest(),
                         "f6603bb81cc0de0e62fa312fb0bb6ed93db22159c05eb9201c801b6dad887b78")
        lines = PLAN.read_text().splitlines()
        audit = json.loads(AUDIT.read_text())
        self.assertEqual({row["serie"] for row in audit}, set(self.series))
        self.assertEqual(len(audit), 18)
        for entry in audit:
            key = entry["serie"]
            d = self.series[key]
            with self.subTest(serie=key):
                index = d["line"] - 1
                self.assertEqual(lines[index], entry["fila_original"])
                self.assertEqual((entry["linea"], entry["tabla"], entry["pagina"]), (index+1, d["table"], d["page"]))
                heading_index = max(i for i in range(index) if re.match(r"^Tabla \d+\.", lines[i]))
                self.assertTrue(lines[heading_index].startswith(f'Tabla {d["table"]}.'))
                page = next(int(line) for line in lines[index:] if line.isdigit())
                self.assertEqual(page, d["page"])
                source_cells = cells(lines[index])
                self.assertEqual(source_cells[0], d["original"])
                offset = entry["offset"]
                headings = cells(lines[heading_index + 2])[offset:]
                labels = cells(lines[heading_index + 4])[offset:]
                self.assertEqual(len(labels), len(d["points"]))
                self.assertEqual(len(source_cells[offset:]), len(labels))
                for (year, published), header, label, raw in zip(d["points"], headings, labels, source_cells[offset:]):
                    self.assertEqual(int(label or header.split()[-1]), year)
                    if year == d["points"][0][0]:
                        self.assertEqual(header, "Histórico")
                    if year == 2025:
                        self.assertEqual(header, "Est. 2025")
                    if year == 2026:
                        self.assertEqual(header, "Proyecciones")
                    original = number(raw)
                    if entry["magnitud_positiva"]:
                        self.assertLess(original, 0)
                        original = abs(original)
                    self.assertEqual(original, published, f"{key} {year}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
