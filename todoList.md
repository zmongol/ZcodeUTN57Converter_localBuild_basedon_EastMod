based on https://github.com/zmongol/z52-traditional-mongolian-unicode-proposal/blob/main/WG2_Unicode_Traditional_Mongolian_Z52_Proposal.pdf help me build a 2 way conversion backend solution to convert UTN57 to Zcode, and Zcode to UTN57. 

this will server as the backbone. 

Since you are building a Flutter translator app and training sequence-to-sequence models, the distinction between where you use Zcode and UTN #57 is critical for both performance and future-proofing.

Here is a recommended architectural breakdown for your app:
1. Database & AI Training: 
Use ZcodeThink of Zcode as your "High-Fidelity Source Code." Standard Unicode (including parts of UTN #57) can sometimes be ambiguous—different code points can look identical, which confuses AI models.Why at the Database/AI level?Data Integrity: Zcode likely maps 1:1 to the specific Mongolian glyphs/variants without the "guessing" that standard Unicode sometimes requires.Model Accuracy: When training your .pth models, using a clean, consistent encoding like Zcode reduces "noise." The model learns the mapping between Cyrillic and Traditional Mongolian much faster because the target (Zcode) is more logical.Internal Logic: For sorting, searching, and text processing inside your app, Zcode is your "Internal Language."

2. UI & Rendering: 
The "Hybrid" LayerThis is where Flutter gets tricky. Flutter’s text engine (LibTxt/Skia/Impeller) is designed for standard Unicode.The Problem: If you try to display "Raw Zcode" in a standard Flutter Text widget, it might just show boxes or broken characters unless you have a Custom Font specifically mapped to Zcode.The Solution: * If you have a Zcode-compatible font, you can use Zcode directly in the UI. This gives you total control over how the vertical text looks.If you want to use system fonts (like those provided by Apple or Google), you will need to "transpile" your Zcode into UTN #57/Unicode right before it hits the Text() widget.

3. The "Export" Layer: 
Use UTN #57This is the most important part for the "Strength of Mongolia" we discussed earlier.Social/Sharing: If a user copies text from your app to paste into WhatsApp or a Facebook post, it must be UTN #57. * Why? Because other apps don't know what "Zcode" is. If you export Zcode, other people will just see gibberish. By exporting to the standard, your app helps "populate" the internet with readable Mongolian script.

The Recommended Workflow (The "Pipeline")Input: User types in Cyrillic or UTN57.Processing: Your AI Model (trained on Zcode) converts it to Zcode.Storage: Save the result in your Database as Zcode (to keep it perfect).Display (UI): * Option A: Use a Zcode-mapped font in Flutter for perfect vertical rendering.Option B: Use a converter.toUnicode(zcodeText) function to show it in standard widgets.Share/Export: Always convert to UTN #57/Standard Unicode so the rest of the world can read it.

Comparison TableLayerRecommended FormatReasonAI Training (.pth)ZcodeHigher "Signal-to-Noise" ratio for the model.Local DatabaseZcodePrevents data corruption from "Auto-correcting" Unicode.Flutter UIZcode (with Font)Best visual control for vertical ligatures.ClipBoard / APIUTN #57Interoperability. Makes your app part of the global web.


https://github.com/east-mod/meco
