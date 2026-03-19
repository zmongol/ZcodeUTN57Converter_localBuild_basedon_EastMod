from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT / "vendor" / "eastmod_codeConverter_meco"
JAVA = ROOT / ".tools" / "jdk11" / "jdk-11.0.30+7" / "bin" / "java.exe"
CLASSPATH_FILE = REPO / "target" / "classpath.txt"
DATA_DIR = ROOT / "data"


def visible_text(text: str) -> str:
    return text.replace(" ", "␠")


def core_text(text: str) -> str:
    return text.strip(" ")


def context_name(text: str) -> str:
    left = text.startswith(" ")
    right = text.endswith(" ")
    if left and right:
        return "isolated_or_bounded"
    if left:
        return "head"
    if right:
        return "tail"
    return "middle"


LETTER_FAMILY_LABELS = {
    0x180A: "Nirugu",
    0x180B: "FVS1",
    0x180C: "FVS2",
    0x180D: "FVS3",
    0x180E: "MVS",
    0x202F: "NNBSP",
    0x1820: "A",
    0x1821: "E",
    0x1822: "I",
    0x1823: "O",
    0x1824: "U",
    0x1825: "OE",
    0x1826: "UE",
    0x1827: "EE",
    0x1828: "N",
    0x1829: "NG",
    0x182A: "B",
    0x182B: "P",
    0x182C: "H",
    0x182D: "G",
    0x182E: "M",
    0x182F: "L",
    0x1830: "S",
    0x1831: "SH",
    0x1832: "T",
    0x1833: "D",
    0x1834: "CH",
    0x1835: "J",
    0x1836: "Y",
    0x1837: "R",
    0x1838: "W",
    0x1839: "F",
    0x183A: "K",
    0x183B: "KH",
    0x183C: "TS",
    0x183D: "Z",
    0x183E: "HH",
    0x183F: "RH",
    0x1840: "LH",
    0x1841: "ZH",
    0x1842: "CHI",
}


def family_label(text: str) -> str:
    for ch in text:
        codepoint = ord(ch)
        if codepoint in LETTER_FAMILY_LABELS:
            return LETTER_FAMILY_LABELS[codepoint]
        if 0x1820 <= codepoint <= 0x1842:
            return f"Mongolian U+{codepoint:04X}"
    if not text:
        return "Empty"
    return "Punctuation / Other"


def markdown_escape(text: str) -> str:
    return text.replace("|", "\\|")


def render_family_section(title: str, rows: list[dict], columns: list[tuple[str, str]]) -> list[str]:
    lines = [f"### {title}", ""]
    header = "| " + " | ".join(label for label, _ in columns) + " |"
    rule = "| " + " | ".join("---" for _ in columns) + " |"
    lines.append(header)
    lines.append(rule)
    for row in rows:
        lines.append(
            "| "
            + " | ".join(markdown_escape(str(row.get(key, ""))) for _, key in columns)
            + " |"
        )
    lines.append("")
    return lines


def build_human_report(summary: dict, normalized_forward_rows: list[dict], normalized_reverse_rows: list[dict]) -> str:
    lines: list[str] = []
    lines.append("# EastMod Mapping Report")
    lines.append("")
    lines.append("Code-derived mapping report generated from the live EastMod converter logic.")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Generated at: {summary['generated_at']}")
    lines.append(f"- Forward contextual rows: {summary['forward_entry_count']}")
    lines.append(f"- Reverse contextual rows: {summary['reverse_entry_count']}")
    lines.append(f"- Unique forward core source sequences: {len({row['source_core_uplus'] for row in normalized_forward_rows})}")
    lines.append(f"- Unique reverse core source sequences: {len({row['source_core_uplus'] for row in normalized_reverse_rows})}")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append("- `␠` means a literal boundary space used by EastMod to encode positional context.")
    lines.append("- `head`, `middle`, `tail`, and `isolated_or_bounded` are contextual forms, not four separate alphabets.")
    lines.append("- The EastMod implementation is contextual, so these tables are implementation-derived rather than PDF-spec-derived.")
    lines.append("")

    forward_groups: dict[str, list[dict]] = {}
    for row in normalized_forward_rows:
        forward_groups.setdefault(family_label(row["source_core"]), []).append(row)

    reverse_groups: dict[str, list[dict]] = {}
    for row in normalized_reverse_rows:
        reverse_groups.setdefault(family_label(row["delehi_display"].replace("␠", "")), []).append(row)

    lines.append("## Forward: UTN57 / Delehi to Z52")
    lines.append("")
    for family in sorted(forward_groups):
        rows = sorted(
            forward_groups[family],
            key=lambda row: (row["source_core_uplus"], row["context"], row["source_uplus"], row["z52_uplus"]),
        )
        lines.extend(
            render_family_section(
                family,
                rows,
                [
                    ("Context", "context"),
                    ("UTN57", "source_display"),
                    ("UTN57 U+", "source_uplus"),
                    ("Z52", "z52_display"),
                    ("Z52 U+", "z52_uplus"),
                    ("Mapper", "mapper"),
                ],
            )
        )

    lines.append("## Reverse: Z52 to UTN57 / Delehi")
    lines.append("")
    for family in sorted(reverse_groups):
        rows = sorted(
            reverse_groups[family],
            key=lambda row: (row["source_core_uplus"], row["context"], row["delehi_uplus"]),
        )
        lines.extend(
            render_family_section(
                family,
                rows,
                [
                    ("Context", "context"),
                    ("Z52", "source_display"),
                    ("Z52 U+", "source_uplus"),
                    ("UTN57", "delehi_display"),
                    ("UTN57 U+", "delehi_uplus"),
                ],
            )
        )

    return "\n".join(lines)


def run_dump() -> dict:
    classpath = "target/classes;" + CLASSPATH_FILE.read_text(encoding="utf-8").strip()
    command = [
        str(JAVA),
        "-Dfile.encoding=UTF-8",
        "-cp",
        classpath,
        "com.zvvnmod.meco.cli.DumpEastmodMappingsCli",
    ]
    completed = subprocess.run(
        command,
        cwd=REPO,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.decode("utf-8", errors="replace"))
    return json.loads(completed.stdout.decode("utf-8"))


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    payload = run_dump()

    (DATA_DIR / "eastmod_mapping_dump.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    forward_rows = payload["forward_entries"]
    reverse_rows = payload["reverse_entries"]

    normalized_forward_rows = [
        {
            "mapper": row["mapper"],
            "context": context_name(row["source"]),
            "source_display": visible_text(row["source"]),
            "source_uplus": row["source_uplus"],
            "source_core": core_text(row["source"]),
            "source_core_uplus": " ".join(f"U+{ord(ch):04X}" for ch in core_text(row["source"])),
            "z52_display": visible_text(row["z52"]),
            "z52_uplus": row["z52_uplus"],
        }
        for row in forward_rows
    ]
    normalized_reverse_rows = [
        {
            "context": context_name(row["source"]),
            "source_display": visible_text(row["source"]),
            "source_uplus": row["source_uplus"],
            "source_core": core_text(row["source"]),
            "source_core_uplus": " ".join(f"U+{ord(ch):04X}" for ch in core_text(row["source"])),
            "delehi_display": visible_text(row["delehi"]),
            "delehi_uplus": row["delehi_uplus"],
        }
        for row in reverse_rows
    ]

    write_csv(
        DATA_DIR / "eastmod_utn57_to_z52_mapping.csv",
        forward_rows,
        [
            "mapper",
            "source",
            "source_uplus",
            "internal",
            "internal_uplus",
            "declared_internal",
            "declared_internal_uplus",
            "matches_declared_internal",
            "z52",
            "z52_uplus",
        ],
    )
    write_csv(
        DATA_DIR / "eastmod_utn57_to_z52_mapping_normalized.csv",
        normalized_forward_rows,
        [
            "mapper",
            "context",
            "source_display",
            "source_uplus",
            "source_core",
            "source_core_uplus",
            "z52_display",
            "z52_uplus",
        ],
    )
    write_csv(
        DATA_DIR / "eastmod_z52_to_utn57_mapping.csv",
        reverse_rows,
        [
            "source",
            "source_uplus",
            "internal",
            "internal_uplus",
            "declared_internal",
            "declared_internal_uplus",
            "matches_declared_internal",
            "delehi",
            "delehi_uplus",
        ],
    )
    write_csv(
        DATA_DIR / "eastmod_z52_to_utn57_mapping_normalized.csv",
        normalized_reverse_rows,
        [
            "context",
            "source_display",
            "source_uplus",
            "source_core",
            "source_core_uplus",
            "delehi_display",
            "delehi_uplus",
        ],
    )

    summary = {
        "generated_at": payload["generated_at"],
        "forward_entry_count": len(forward_rows),
        "reverse_entry_count": len(reverse_rows),
        "forward_declared_internal_mismatches": sum(0 if row["matches_declared_internal"] else 1 for row in forward_rows),
        "reverse_declared_internal_mismatches": sum(0 if row["matches_declared_internal"] else 1 for row in reverse_rows),
        "files": {
            "dump_json": "data/eastmod_mapping_dump.json",
            "forward_csv": "data/eastmod_utn57_to_z52_mapping.csv",
            "forward_csv_normalized": "data/eastmod_utn57_to_z52_mapping_normalized.csv",
            "reverse_csv": "data/eastmod_z52_to_utn57_mapping.csv",
            "reverse_csv_normalized": "data/eastmod_z52_to_utn57_mapping_normalized.csv",
        },
    }
    (DATA_DIR / "eastmod_mapping_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    (DATA_DIR / "eastmod_mapping_human_report.md").write_text(
        build_human_report(summary, normalized_forward_rows, normalized_reverse_rows),
        encoding="utf-8",
    )

    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()