"""Streamlit UI for UTN57 <-> Zcode two-way converter testing."""

from __future__ import annotations

import json
import sys
from dataclasses import asdict
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.utn57_to_zcode import UTN57ToZcodeConverter
from src.zcode_to_utn57 import ZcodeToUTN57Converter

MAPPING_PATH = ROOT / "data" / "appendix2_mapping.json"
FONT_PATH = ROOT / "data" / "z52tsagaantig.ttf"


def _font_face_css() -> str:
    """Return a @font-face block with the Z52 font embedded as base64."""
    import base64
    if not FONT_PATH.exists():
        return ""  # graceful degradation — font simply won't apply
    b64 = base64.b64encode(FONT_PATH.read_bytes()).decode("ascii")
    return (
        "@font-face {\n"
        "  font-family: 'Z52TsagaanTig';\n"
        f"  src: url('data:font/truetype;base64,{b64}') format('truetype');\n"
        "  font-weight: normal;\n"
        "  font-style: normal;\n"
        "}\n"
    )


# ── CSS injected once at startup ──────────────────────────────────────────────
# NOTE: font_face is prepended at render time via string concatenation,
# NOT .format(), so CSS curly braces never need escaping.
VERTICAL_CSS = """
<style>

/* ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   MONGOLIAN VERTICAL INPUT — also make textareas vertical
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ */
.stTextArea textarea {
    writing-mode: vertical-lr !important;
    text-orientation: upright !important;
    font-family: 'Z52TsagaanTig', 'Noto Sans Mongolian', serif !important;
    font-size: 1.6rem !important;
    line-height: 2.2 !important;
    letter-spacing: 0.12em !important;
    direction: ltr !important;
    unicode-bidi: plaintext !important;
    height: 420px !important;
    resize: vertical;
}

/* ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   MONGOLIAN VERTICAL OUTPUT COLUMN
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ */
.mong-vertical {
    /* ── writing direction ───────────────────────────── */
    writing-mode: vertical-lr;
    text-orientation: upright;   /* upright = glyphs stand upright, not rotated */
    direction: ltr;
    unicode-bidi: plaintext;

    /* ── font ────────────────────────────────────────── */
    font-family: 'Z52TsagaanTig', 'Noto Sans Mongolian', serif;
    font-size: 2.2rem;
    line-height: 2.2;
    letter-spacing: 0.12em;
    color: #111;

    /* ── dimensions: tall narrow column ─────────────── */
    height: 480px;           /* this is the vertical length of the column  */
    width: fit-content;      /* only as wide as the characters need         */
    min-width: 3.6rem;
    max-width: 220px;        /* prevent runaway width when content is short  */
    overflow-y: auto;        /* scroll within the column for long text       */
    overflow-x: hidden;

    /* ── keep characters together ────────────────────── */
    white-space: nowrap;
    word-break: keep-all;

    /* ── visual chrome ───────────────────────────────── */
    border: 2px solid #b5a088;
    border-radius: 6px;
    padding: 14px 10px;
    background: #fffef8;
    box-shadow: 2px 2px 8px rgba(0,0,0,0.10);

    display: block;
    margin: 0 auto;
}

/* Dark-mode override */
@media (prefers-color-scheme: dark) {
    .mong-vertical {
        background: #1a1a12;
        border-color: #6a5a40;
        color: #e8e0c8;
    }
    .stTextArea textarea {
        background: #1a1a12 !important;
        color: #e8e0c8 !important;
    }
}

/* ── codepoint strip — stays horizontal below the column ── */
.cp-strip {
    font-family: monospace;
    font-size: 0.70rem;
    color: #666;
    margin-top: 8px;
    word-break: break-all;
    overflow-wrap: anywhere;
    line-height: 1.8;
    text-align: center;
}

/* ── section label ──────────────────────────────────────── */
.section-label {
    font-weight: 600;
    font-size: 0.85rem;
    color: #555;
    margin-bottom: 6px;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    text-align: center;
}

/* ── center the output column nicely ──────────────────────── */
.mong-col-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 100%;
}
</style>
"""


@st.cache_resource
def load_converters() -> tuple[UTN57ToZcodeConverter, ZcodeToUTN57Converter]:
    fwd = UTN57ToZcodeConverter(MAPPING_PATH, use_local_meco=True)
    rev = ZcodeToUTN57Converter(MAPPING_PATH, use_local_meco=True)
    return fwd, rev


def codepoints(text: str) -> str:
    return "  ".join(f"U+{ord(ch):04X}" for ch in text) if text else "—"


def vertical_display(text: str, label: str) -> None:
    """Render text inside a properly upright vertical Mongolian column."""
    import html as _html
    safe = _html.escape(text) if text else "<span style='color:#aaa;font-size:1rem;writing-mode:horizontal-tb'>—</span>"
    cp = f'<div class="cp-strip">{codepoints(text)}</div>' if text else ""
    st.markdown(
        f'<div class="mong-col-wrap">'
        f'<div class="section-label">{label}</div>'
        f'<div class="mong-vertical">{safe}</div>'
        f'{cp}'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_diagnostics(diags: list) -> None:
    if not diags:
        st.success("No issues — clean conversion.")
        return
    for d in diags:
        d_dict = asdict(d) if hasattr(d, "__dataclass_fields__") else d
        msg = d_dict.get("message", "")
        alts = d_dict.get("alternatives") or d_dict.get("input_sequence") or []
        st.warning(f"Position {d_dict.get('index', '?')}: {msg}")
        if alts:
            st.caption(f"Tokens / alternatives: `{alts}`")


def render_backend_status(result, converter, title: str) -> None:
    status = result if result is not None else None
    if status is None:
        snapshot = converter.backend_status()
        backend = snapshot["backend"]
        message = snapshot["message"]
    else:
        backend = result.backend
        message = result.backend_message

    with st.container(border=True):
        st.markdown(f"**{title}**")
        if backend == "local_meco":
            st.success(message)
        else:
            st.warning(message)


# ── Page setup ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Zcode ↔ UTN57 Converter",
    page_icon="🔄",
    layout="wide",
)

st.markdown(
    "<style>" + _font_face_css() + "</style>" + VERTICAL_CSS,
    unsafe_allow_html=True,
)

st.title("🔄 Zcode ↔ UTN57 Converter")
st.caption(
    "Traditional Mongolian script — vertical display (writing-mode: vertical-lr). "
    "Runtime conversion uses the local forked MECO logic; Appendix 2 data is kept for diagnostics."
)

if not MAPPING_PATH.exists():
    st.error(
        f"Mapping file not found: `{MAPPING_PATH}`\n\n"
        "Run the parser first:\n```\npython tools/parse_appendix2.py\n```"
    )
    st.stop()

forward_conv, reverse_conv = load_converters()

tab_fwd, tab_rev = st.tabs(["UTN57 → Zcode  (INPUT path)", "Zcode → UTN57  (OUTPUT path)"])

# ── Tab 1: UTN57 → Zcode ──────────────────────────────────────────────────────
with tab_fwd:
    st.subheader("UTN57 → Zcode")
    st.caption("Type or paste legacy UTN57 / Mongolian Unicode text — displays vertically as Traditional Mongolian.")
    result_fwd = None

    # ── row: input | output columns (both vertical) ──
    col_in, col_out = st.columns([1, 1], gap="large")

    with col_in:
        st.markdown("**Input — UTN57 text**")
        utn_input = st.text_area(
            label="Input — UTN57 text",
            height=420,
            placeholder="Paste UTN57 Mongolian Unicode here…",
            key="utn_input",
            label_visibility="collapsed",
        )

    with col_out:
        if utn_input:
            result_fwd = forward_conv.convert(utn_input)
            vertical_display(result_fwd.output, "Zcode output")
        else:
            vertical_display("", "Zcode output")

    render_backend_status(result_fwd, forward_conv, "Runtime backend status")

    # ── diagnostics row below ──
    if utn_input:
        with st.expander("Diagnostics & ambiguities", expanded=bool(result_fwd.diagnostics)):
            render_diagnostics(result_fwd.diagnostics)
            amb = forward_conv.ambiguity_report()
            if amb["ambiguous_count"]:
                st.divider()
                st.markdown(f"**⚠️ {amb['ambiguous_count']} forward ambiguities (canonical choice applied):**")
                for seq, opts in amb["ambiguous_sequences"].items():
                    st.markdown(f"- `{seq}` → `{opts[0]}`  *(also: {opts[1:]})*")

# ── Tab 2: Zcode → UTN57 ──────────────────────────────────────────────────────
with tab_rev:
    st.subheader("Zcode → UTN57")
    st.caption("Type or paste Z52 Zcode element characters — displays converted UTN57 vertically.")
    result_rev = None

    col_in2, col_out2 = st.columns([1, 1], gap="large")

    with col_in2:
        st.markdown("**Input — Zcode text**")
        z_input = st.text_area(
            label="Input — Zcode text",
            height=420,
            placeholder="Paste Z52/Zcode characters here…",
            key="z_input",
            label_visibility="collapsed",
        )

    with col_out2:
        if z_input:
            result_rev = reverse_conv.convert(z_input)
            vertical_display(result_rev.output, "UTN57 output")
        else:
            vertical_display("", "UTN57 output")

    render_backend_status(result_rev, reverse_conv, "Runtime backend status")

    # ── diagnostics row below ──
    if z_input:
        with st.expander("Diagnostics & ambiguities", expanded=bool(result_rev.diagnostics)):
            render_diagnostics(result_rev.diagnostics)
            amb_r = reverse_conv.ambiguity_report()
            if amb_r["ambiguous_count"]:
                st.divider()
                st.markdown(f"**⚠️ {amb_r['ambiguous_count']} reverse ambiguities (canonical choice applied):**")
                for seq, opts in amb_r["ambiguous_sequences"].items():
                    st.markdown(f"- `{seq}` → `{opts[0]}`  *(also: {opts[1:]})*")

# ── Sidebar: stats ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("Mapping stats")
    payload = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))
    entries = payload.get("entries", [])
    usable = [e for e in entries if e.get("legacy_sequence") and e.get("zcode_sequence")]
    st.metric("Total rows parsed", len(entries))
    st.metric("Usable mappings", len(usable))
    fwd_amb = forward_conv.ambiguity_report()["ambiguous_count"]
    rev_amb = reverse_conv.ambiguity_report()["ambiguous_count"]
    st.metric("Forward ambiguities (UTN57→Z)", fwd_amb)
    st.metric("Reverse ambiguities (Z→UTN57)", rev_amb)
    st.divider()
    st.markdown("**Backend readiness**")
    render_backend_status(None, forward_conv, "UTN57 → Zcode")
    render_backend_status(None, reverse_conv, "Zcode → UTN57")
    st.divider()
    st.markdown("**Writing orientation**")
    st.caption("`writing-mode: vertical-lr` — Traditional Mongolian top-to-bottom, left-to-right column order.")
    st.divider()
    st.caption("Source: WG2_Unicode_Traditional_Mongolian_Z52_Proposal")
    st.caption("Runtime: local vendor/eastmod_codeConverter_meco CLI")
    st.caption("Diagnostics: data/appendix2_mapping.json")
