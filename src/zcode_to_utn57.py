from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.meco_local_runner import LocalMecoError, LocalMecoRunner


@dataclass
class ConversionDiagnostic:
    index: int
    message: str
    input_sequence: list[str] = field(default_factory=list)
    alternatives: list[list[str]] = field(default_factory=list)


@dataclass
class ConversionResult:
    output: str
    diagnostics: list[ConversionDiagnostic]
    backend: str
    backend_message: str


class ZcodeToUTN57Converter:
    def __init__(
        self,
        mapping_path: str | Path = "data/appendix2_mapping.json",
        use_local_meco: bool = False,
    ) -> None:
        self.mapping_path = Path(mapping_path)
        self.use_local_meco = use_local_meco
        self.local_meco = LocalMecoRunner(self.mapping_path.resolve().parents[1])
        payload = json.loads(self.mapping_path.read_text(encoding="utf-8"))
        entries: list[dict[str, Any]] = payload.get("entries", [])

        self._reverse: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
        self._trie: dict[str, Any] = {}
        self._build_reverse(entries)
        self._build_trie()

    @staticmethod
    def _token_to_char(token: str) -> str:
        return chr(int(token[2:], 16))

    @staticmethod
    def _is_zcode_char(ch: str) -> bool:
        cp = ord(ch)
        return 0x1865 <= cp <= 0x18AF

    def _canonical_legacy(self, options: list[tuple[str, ...]]) -> tuple[str, ...]:
        # Canonical choice: shortest sequence, then lexicographic order for determinism.
        return sorted(options, key=lambda seq: (len(seq), seq))[0]

    def _build_reverse(self, entries: list[dict[str, Any]]) -> None:
        for entry in entries:
            zseq = tuple(entry.get("zcode_sequence") or [])
            lseq = tuple(entry.get("legacy_sequence") or [])
            if not zseq or not lseq:
                continue
            self._reverse.setdefault(zseq, [])
            if lseq not in self._reverse[zseq]:
                self._reverse[zseq].append(lseq)

    def _build_trie(self) -> None:
        for zseq, options in self._reverse.items():
            node = self._trie
            for ch in zseq:
                node = node.setdefault(ch, {})
            node["_legacy"] = self._canonical_legacy(options)
            if len(options) > 1:
                node["_alternatives"] = options

    def ambiguity_report(self) -> dict[str, Any]:
        ambiguous = {
            " ".join(zseq): [" ".join(opt) for opt in options]
            for zseq, options in self._reverse.items()
            if len(options) > 1
        }
        return {
            "ambiguous_count": len(ambiguous),
            "ambiguous_sequences": ambiguous,
        }

    def backend_status(self) -> dict[str, str]:
        if not self.use_local_meco:
            return {
                "backend": "appendix2_fallback",
                "message": "Using Appendix 2 mapping only for this converter instance.",
            }
        error = self.local_meco.availability_error()
        if error is None:
            return {
                "backend": "local_meco",
                "message": "Using the locally compiled MECO Java converter.",
            }
        return {
            "backend": "appendix2_fallback",
            "message": f"Local MECO unavailable: {error}",
        }

    def convert(self, text: str) -> ConversionResult:
        if self.use_local_meco and text:
            try:
                output = self.local_meco.convert("z52_to_delehi", text)
                return ConversionResult(
                    output=output,
                    diagnostics=[],
                    backend="local_meco",
                    backend_message="Converted with the locally compiled MECO Java converter.",
                )
            except LocalMecoError as exc:
                fallback_diag = ConversionDiagnostic(
                    index=0,
                    message=f"Local MECO unavailable ({exc}); used Appendix 2 fallback mapping.",
                    input_sequence=[],
                    alternatives=[],
                )
                local = self._convert_local(text)
                return ConversionResult(
                    output=local.output,
                    diagnostics=[fallback_diag] + local.diagnostics,
                    backend="appendix2_fallback",
                    backend_message=f"Converted with Appendix 2 fallback mapping because local MECO was unavailable: {exc}",
                )

        local = self._convert_local(text)
        status = self.backend_status()
        return ConversionResult(
            output=local.output,
            diagnostics=local.diagnostics,
            backend=status["backend"],
            backend_message=status["message"],
        )

    def _convert_local(self, text: str) -> ConversionResult:
        chars = list(text)
        output_parts: list[str] = []
        diagnostics: list[ConversionDiagnostic] = []

        i = 0
        while i < len(chars):
            if not self._is_zcode_char(chars[i]):
                output_parts.append(chars[i])
                i += 1
                continue

            node = self._trie
            j = i
            best_j = -1
            best_legacy: tuple[str, ...] | None = None
            best_alternatives: list[tuple[str, ...]] | None = None

            while j < len(chars) and chars[j] in node:
                node = node[chars[j]]
                j += 1
                if "_legacy" in node:
                    best_j = j
                    best_legacy = node["_legacy"]
                    best_alternatives = node.get("_alternatives")

            if best_legacy is not None:
                output_parts.append("".join(self._token_to_char(tok) for tok in best_legacy))
                if best_alternatives and len(best_alternatives) > 1:
                    diagnostics.append(
                        ConversionDiagnostic(
                            index=i,
                            message="Ambiguous Zcode sequence resolved using canonical legacy mapping.",
                            input_sequence=chars[i:best_j],
                            alternatives=[list(opt) for opt in best_alternatives],
                        )
                    )
                i = best_j
                continue

            output_parts.append(chars[i])
            diagnostics.append(
                ConversionDiagnostic(
                    index=i,
                    message="No Zcode->UTN57 mapping for character; passed through unchanged.",
                    input_sequence=[chars[i]],
                )
            )
            i += 1

        return ConversionResult(
            output="".join(output_parts),
            diagnostics=diagnostics,
            backend="appendix2_fallback",
            backend_message="Converted with Appendix 2 fallback mapping.",
        )
