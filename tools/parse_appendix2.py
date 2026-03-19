from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

APPENDIX_MARKER = "Appendix 2: Mapping table from Existing Unicode to Zcode Proposal"
ROW_START_RE = re.compile(
    r"^\s*(\d{1,3})(?:\s*/\s*|\s+)(?:U\+[0-9A-Fa-f]{4}|[0-9A-Fa-f]{4}|FVS[1-4]|MVS|NIRUGU)"
)
VARIANT_RE = re.compile(r"\b([A-Z]{1,4}-\d+)\b")
POSITION_TOKENS = (
    "Isolate", "Isolate_0", "Isolate_1", "Isolate_2", "Isolate_3",
    "Initial", "Initial_0", "Initial_1", "Initial_2", "Initial_3",
    "Medial", "Medial_0", "Medial_1", "Medial_2", "Medial_3",
    "Final", "Final_0", "Final_1", "Final_2", "Final_3",
)
POSITION_RE = re.compile(r"\\b(" + "|".join(re.escape(p) for p in POSITION_TOKENS) + r")\\b")

TOKEN_RE = re.compile(r"U\+[0-9A-Fa-f]{4}|FVS[1-4]|MVS|NIRUGU|\b18[0-9A-Fa-f]{2}\b")
MONGOLIAN_CHAR_RE = re.compile(r"[\u1800-\u18AF]")
MONGOLIAN_SEQ_RE = re.compile(r"(?:[\u1800-\u18AF]\s*(?:\+\s*[\u1800-\u18AF]\s*)*)")
TEMP_UNICODE_RE = re.compile(r"U\+18[6-9A-Fa-f][0-9A-Fa-f]")

CONTROL_TO_U = {
    "NIRUGU": "U+180A",
    "FVS1": "U+180B",
    "FVS2": "U+180C",
    "FVS3": "U+180D",
    "MVS": "U+180E",
    "FVS4": "U+180F",
}


@dataclass
class MappingEntry:
    row_id: int
    variant: str | None
    position: str | None
    legacy_sequence: list[str]
    zcode_sequence: list[str]
    component_names: str | None
    temp_unicode: list[str]
    has_nil: bool
    parse_warnings: list[str]
    raw_text: str


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def tokenize_legacy(raw: str) -> list[str]:
    tokens: list[str] = []
    for match in TOKEN_RE.finditer(raw):
        token = match.group(0)
        if token in CONTROL_TO_U:
            tokens.append(CONTROL_TO_U[token])
            continue

        if token.startswith("18") and not token.startswith("U+"):
            token = f"U+{token.upper()}"
        else:
            token = token.upper()

        if token.startswith("U+"):
            cp = int(token[2:], 16)
            if 0x1800 <= cp <= 0x1842 or 0x180A <= cp <= 0x180F:
                tokens.append(token)
    return tokens


def extract_zcode_sequence(raw: str, position: str | None) -> tuple[list[str], bool]:
    cursor = raw
    if position:
        idx = raw.find(position)
        if idx >= 0:
            cursor = raw[idx + len(position):]

    nil_match = re.search(r"\bNIL\b|\bNil\b", cursor)
    seq_match = MONGOLIAN_SEQ_RE.search(cursor)

    if nil_match and (not seq_match or nil_match.start() <= seq_match.start()):
        return [], True

    if not seq_match:
        return [], False

    chars = MONGOLIAN_CHAR_RE.findall(seq_match.group(0))
    return chars, False


def extract_component_names(raw: str, position: str | None, zcode_seq: list[str]) -> str | None:
    cursor = raw
    if position:
        idx = raw.find(position)
        if idx >= 0:
            cursor = raw[idx + len(position):]

    if zcode_seq:
        seq_pattern = re.escape("+".join(zcode_seq))
        cursor = re.sub(seq_pattern, " ", cursor, count=1)
        # Also handle space-surrounded plus signs used by PDF extraction.
        seq_pattern_spaced = r"\s*\+\s*".join(re.escape(ch) for ch in zcode_seq)
        cursor = re.sub(seq_pattern_spaced, " ", cursor, count=1)

    cursor = TEMP_UNICODE_RE.sub(" ", cursor)
    cursor = TOKEN_RE.sub(" ", cursor)
    cursor = VARIANT_RE.sub(" ", cursor)
    cursor = POSITION_RE.sub(" ", cursor)
    cursor = normalize_space(cursor)
    if not cursor:
        return None
    return cursor


def parse_row(lines: list[str]) -> MappingEntry:
    raw_text = normalize_space(" ".join(line.strip() for line in lines if line.strip()))
    row_start = ROW_START_RE.match(lines[0])
    row_id = int(row_start.group(1)) if row_start else -1

    variant_match = VARIANT_RE.search(raw_text)
    variant = variant_match.group(1) if variant_match else None

    position_match = POSITION_RE.search(raw_text)
    position = position_match.group(1) if position_match else None

    legacy_sequence = tokenize_legacy(raw_text)
    zcode_sequence, has_nil = extract_zcode_sequence(raw_text, position)
    temp_unicode = [m.group(0).upper() for m in TEMP_UNICODE_RE.finditer(raw_text)]
    component_names = extract_component_names(raw_text, position, zcode_sequence)

    warnings: list[str] = []
    if not variant:
        warnings.append("missing_variant")
    if not position:
        warnings.append("missing_position")
    if not legacy_sequence:
        warnings.append("missing_legacy_sequence")
    if not zcode_sequence and not has_nil:
        warnings.append("missing_zcode_sequence")

    return MappingEntry(
        row_id=row_id,
        variant=variant,
        position=position,
        legacy_sequence=legacy_sequence,
        zcode_sequence=zcode_sequence,
        component_names=component_names,
        temp_unicode=temp_unicode,
        has_nil=has_nil,
        parse_warnings=warnings,
        raw_text=raw_text,
    )


def split_rows(lines: list[str]) -> list[list[str]]:
    rows: list[list[str]] = []
    current: list[str] | None = None

    for line in lines:
        if ROW_START_RE.match(line):
            if current:
                rows.append(current)
            current = [line]
        elif current is not None:
            current.append(line)

    if current:
        rows.append(current)
    return rows


def load_appendix_lines(source_path: Path) -> list[str]:
    all_lines = source_path.read_text(encoding="utf-8", errors="replace").splitlines()
    start_idx = -1
    for i, line in enumerate(all_lines):
        if APPENDIX_MARKER in line:
            start_idx = i
            break

    if start_idx < 0:
        raise ValueError(f"Could not find appendix marker: {APPENDIX_MARKER}")

    return all_lines[start_idx:]


def build_diagnostics(entries: list[MappingEntry]) -> dict[str, Any]:
    incomplete = [e.row_id for e in entries if e.parse_warnings]
    usable = [e for e in entries if e.legacy_sequence and e.zcode_sequence]

    reverse: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
    for entry in usable:
        zkey = tuple(entry.zcode_sequence)
        lkey = tuple(entry.legacy_sequence)
        reverse.setdefault(zkey, [])
        if lkey not in reverse[zkey]:
            reverse[zkey].append(lkey)

    ambiguities = {
        " ".join(z): [" ".join(l) for l in lkeys]
        for z, lkeys in reverse.items()
        if len(lkeys) > 1
    }

    return {
        "total_rows": len(entries),
        "usable_rows": len(usable),
        "incomplete_rows": incomplete,
        "ambiguous_reverse_mappings": ambiguities,
        "ambiguous_reverse_count": len(ambiguities),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Appendix 2 mapping table into JSON.")
    parser.add_argument(
        "--source",
        default="WG2_Unicode_Traditional_Mongolian_Z52_Proposal.pdf.txt",
        help="Path to extracted PDF text file.",
    )
    parser.add_argument(
        "--output",
        default="data/appendix2_mapping.json",
        help="Path to write structured mapping JSON.",
    )
    parser.add_argument(
        "--diag-output",
        default="data/appendix2_mapping_diagnostics.json",
        help="Path to write diagnostics JSON.",
    )
    args = parser.parse_args()

    source_path = Path(args.source)
    output_path = Path(args.output)
    diag_path = Path(args.diag_output)

    appendix_lines = load_appendix_lines(source_path)
    raw_rows = split_rows(appendix_lines)
    entries = [parse_row(row) for row in raw_rows]
    diagnostics = build_diagnostics(entries)

    payload = {
        "metadata": {
            "source": str(source_path),
            "appendix_marker": APPENDIX_MARKER,
            "notes": [
                "Parsed from PDF text extraction; some rows may be incomplete due to table wrapping.",
                "Legacy sequence stores canonical U+ code point tokens in source order.",
                "Rows with has_nil=true intentionally represent no traditional written form.",
            ],
        },
        "entries": [asdict(entry) for entry in entries],
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    diag_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    diag_path.write_text(json.dumps(diagnostics, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Wrote mapping: {output_path}")
    print(f"Wrote diagnostics: {diag_path}")
    print(json.dumps(diagnostics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
