# Zcode UTN57 Converter

Local Traditional Mongolian converter workspace built around the EastMod MECO logic, with a Streamlit UI for testing both directions:

- UTN57 to Zcode
- Zcode to UTN57

The app is local-only. It does not call any remote conversion API.

## Repository Layout

- `app.py`: Streamlit UI
- `src/`: Python converter modules and local Java runner
- `scripts/build_local_meco.ps1`: one-step local Java toolchain bootstrap and MECO build script
- `tests/`: Python tests for the Appendix 2 mapping-based fallback converters
- `tools/parse_appendix2.py`: parser for the proposal appendix mapping table
- `vendor/eastmod_codeConverter_meco`: EastMod fork, tracked as a git submodule

## Conversion Runtime

The UI uses the locally compiled Java MECO converter from the EastMod fork.

Fallback behavior:

- If the local Java runtime or compiled MECO classes are unavailable, the Python converters fall back to the parsed Appendix 2 mapping.
- The UI shows which backend was used for each conversion.

## Clone

Clone with submodules so the EastMod fork is present:

```powershell
git clone --recurse-submodules https://github.com/zmongol/ZcodeUTN57Converter_localBuild_basedon_EastMod.git
```

If you already cloned without submodules:

```powershell
git submodule update --init --recursive
```

## Python Setup

Create and activate a virtual environment, then install Streamlit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install streamlit==1.32.0
```

## Build Local MECO

This script downloads a portable JDK 11 and Maven into `.tools/` if needed, then builds the local EastMod fork and generates the Java runtime classpath.

```powershell
.\scripts\build_local_meco.ps1
```

Useful options:

```powershell
.\scripts\build_local_meco.ps1 -Clean
.\scripts\build_local_meco.ps1 -ForceDownload
```

## Run Tests

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_converters
```

## Run The App

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

Then open:

```text
http://localhost:8502
```

## Notes

- Mongolian text in the UI is rendered vertically.
- The Zcode font is loaded from `data/z52tsagaantig.ttf`.
- The sidebar shows backend readiness and mapping ambiguity diagnostics.
- The EastMod fork includes a local CLI bridge added for this workspace:
  - `com.zvvnmod.meco.cli.LocalConvertCli`

## Source Material

- `WG2_Unicode_Traditional_Mongolian_Z52_Proposal.pdf`
- `WG2_Unicode_Traditional_Mongolian_Z52_Proposal.docx`
- Parsed text and mapping outputs under `data/`