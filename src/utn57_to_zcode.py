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
    input_tokens: list[str] = field(default_factory=list)
    alternatives: list[str] = field(default_factory=list)


@dataclass
class ConversionResult:
    output: str
    diagnostics: list[ConversionDiagnostic]
    backend: str
    backend_message: str


class UTN57ToZcodeConverter:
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

        self._trie: dict[str, Any] = {}
        self._forward: dict[tuple[str, ...], list[str]] = {}
        self._build_forward(entries)
        self._build_trie()

    @staticmethod
    def _char_to_token(ch: str) -> str:
        return f"U+{ord(ch):04X}"

    @staticmethod
    def _token_to_char(token: str) -> str:
        return chr(int(token[2:], 16))

    @staticmethod
    def _canonical_zcode(options: list[str]) -> str:
        # Deterministic canonical choice.
        return sorted(options, key=lambda item: (len(item), item))[0]

    def _build_forward(self, entries: list[dict[str, Any]]) -> None:
        for entry in entries:
            legacy = tuple(entry.get("legacy_sequence") or [])
            zcode = "".join(entry.get("zcode_sequence") or [])
            if not legacy or not zcode:
                continue
            self._forward.setdefault(legacy, [])
            if zcode not in self._forward[legacy]:
                self._forward[legacy].append(zcode)

    def _build_trie(self) -> None:
        for legacy, options in self._forward.items():
            node = self._trie
            for token in legacy:
                node = node.setdefault(token, {})
            node["_zcode"] = self._canonical_zcode(options)
            if len(options) > 1:
                node["_alternatives"] = options

    def ambiguity_report(self) -> dict[str, Any]:
        ambiguous = {
            " ".join(legacy): options
            for legacy, options in self._forward.items()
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
                output = self.local_meco.convert("delehi_to_z52", text)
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
                    input_tokens=[],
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
        tokens = [self._char_to_token(ch) for ch in text]
        output_parts: list[str] = []
        diagnostics: list[ConversionDiagnostic] = []

        i = 0
        while i < len(tokens):
            node = self._trie
            j = i
            best_j = -1
            best_out: str | None = None
            best_alternatives: list[str] | None = None

            while j < len(tokens) and tokens[j] in node:
                node = node[tokens[j]]
                j += 1
                if "_zcode" in node:
                    best_j = j
                    best_out = node["_zcode"]
                    best_alternatives = node.get("_alternatives")

            if best_out is not None:
                output_parts.append(best_out)
                if best_alternatives and len(best_alternatives) > 1:
                    diagnostics.append(
                        ConversionDiagnostic(
                            index=i,
                            message="Ambiguous UTN57 sequence resolved using canonical Zcode mapping.",
                            input_tokens=tokens[i:best_j],
                            alternatives=best_alternatives,
                        )
                    )
                i = best_j
                continue

            # Pass through unmatched code points.
            output_parts.append(self._token_to_char(tokens[i]))
            diagnostics.append(
                ConversionDiagnostic(
                    index=i,
                    message="No UTN57->Zcode mapping for token; passed through unchanged.",
                    input_tokens=[tokens[i]],
                )
            )
            i += 1

        return ConversionResult(
            output="".join(output_parts),
            diagnostics=diagnostics,
            backend="appendix2_fallback",
            backend_message="Converted with Appendix 2 fallback mapping.",
        )
