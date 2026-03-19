# EastMod Mapping Report

Code-derived mapping report generated from the live EastMod converter logic.

## Summary

- Generated at: 2026-03-19T04:49:16.208788100Z
- Forward contextual rows: 871
- Reverse contextual rows: 440
- Unique forward core source sequences: 398
- Unique reverse core source sequences: 111

## Notes

- `␠` means a literal boundary space used by EastMod to encode positional context.
- `head`, `middle`, `tail`, and `isolated_or_bounded` are contextual forms, not four separate alphabets.
- The EastMod implementation is contextual, so these tables are implementation-derived rather than PDF-spec-derived.

## Forward: UTN57 / Delehi to Z52

### A

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠠ | U+0020 U+1820 | ␠ᡥᡧ | U+0020 U+1865 U+1867 | mapper |
| isolated_or_bounded | ␠ᠠ␠ | U+0020 U+1820 U+0020 | ␠ᡥᡧ␠ | U+0020 U+1865 U+1867 U+0020 | mapper |
| middle | ᠠ | U+1820 | ᡥᡧ | U+1865 U+1867 | mapper |
| tail | ᠠ␠ | U+1820 U+0020 | ᡥᡧ␠ | U+1865 U+1867 U+0020 | mapper |
| head | ␠ᠠ᠋ | U+0020 U+1820 U+180B | ␠ᡥᡪ᠋ | U+0020 U+1865 U+186A U+180B | mapper |

### B

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠪ | U+0020 U+182A | ␠ᡳ | U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ᠪ␠ | U+0020 U+182A U+0020 | ␠ᡳ␠ | U+0020 U+1873 U+0020 | mapper |
| middle | ᠪ | U+182A | ᡳ | U+1873 | mapper |
| tail | ᠪ␠ | U+182A U+0020 | ᡳ␠ | U+1873 U+0020 | mapper |
| head | ␠ᠪᠠ | U+0020 U+182A U+1820 | ␠ᡳᡪᡨ | U+0020 U+1873 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠪᠠ␠ | U+0020 U+182A U+1820 U+0020 | ␠ᡳᡪᡨ␠ | U+0020 U+1873 U+186A U+1868 U+0020 | mapper |
| middle | ᠪᠠ | U+182A U+1820 | ᡳᡪᡨ | U+1873 U+186A U+1868 | mapper |
| tail | ᠪᠠ␠ | U+182A U+1820 U+0020 | ᡳᡪᡨ␠ | U+1873 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠪᠡ | U+0020 U+182A U+1821 | ␠ᡳᡪᡨ | U+0020 U+1873 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠪᠡ␠ | U+0020 U+182A U+1821 U+0020 | ␠ᡳᡪᡨ␠ | U+0020 U+1873 U+186A U+1868 U+0020 | mapper |
| middle | ᠪᠡ | U+182A U+1821 | ᡳᡪᡨ | U+1873 U+186A U+1868 | mapper |
| tail | ᠪᠡ␠ | U+182A U+1821 U+0020 | ᡳᡪᡨ␠ | U+1873 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠪᠢ | U+0020 U+182A U+1822 | ␠ᡳᡬᡦ | U+0020 U+1873 U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠪᠢ␠ | U+0020 U+182A U+1822 U+0020 | ␠ᡳᡬᡦ␠ | U+0020 U+1873 U+186C U+1866 U+0020 | mapper |
| middle | ᠪᠢ | U+182A U+1822 | ᡳᡬᡦ | U+1873 U+186C U+1866 | mapper |
| tail | ᠪᠢ␠ | U+182A U+1822 U+0020 | ᡳᡬᡦ␠ | U+1873 U+186C U+1866 U+0020 | mapper |
| head | ␠ᠪᠣ | U+0020 U+182A U+1823 | ␠ᡴᡭ | U+0020 U+1874 U+186D | mapper |
| isolated_or_bounded | ␠ᠪᠣ␠ | U+0020 U+182A U+1823 U+0020 | ␠ᡴᡭ␠ | U+0020 U+1874 U+186D U+0020 | mapper |
| middle | ᠪᠣ | U+182A U+1823 | ᡴᡭ | U+1874 U+186D | mapper |
| tail | ᠪᠣ␠ | U+182A U+1823 U+0020 | ᡴᡭ␠ | U+1874 U+186D U+0020 | mapper |
| tail | ᠪᠣ᠋␠ | U+182A U+1823 U+180B U+0020 | ᡴᡭ᠋␠ | U+1874 U+186D U+180B U+0020 | mapper |
| head | ␠ᠪᠤ | U+0020 U+182A U+1824 | ␠ᡴᡭ | U+0020 U+1874 U+186D | mapper |
| isolated_or_bounded | ␠ᠪᠤ␠ | U+0020 U+182A U+1824 U+0020 | ␠ᡴᡭ␠ | U+0020 U+1874 U+186D U+0020 | mapper |
| middle | ᠪᠤ | U+182A U+1824 | ᡴᡭ | U+1874 U+186D | mapper |
| tail | ᠪᠤ␠ | U+182A U+1824 U+0020 | ᡴᡭ␠ | U+1874 U+186D U+0020 | mapper |
| tail | ᠪᠤ᠋␠ | U+182A U+1824 U+180B U+0020 | ᡴᡭ᠋␠ | U+1874 U+186D U+180B U+0020 | mapper |
| head | ␠ᠪᠥ | U+0020 U+182A U+1825 | ␠ᡴᡭ | U+0020 U+1874 U+186D | mapper |
| isolated_or_bounded | ␠ᠪᠥ␠ | U+0020 U+182A U+1825 U+0020 | ␠ᡴᡭ␠ | U+0020 U+1874 U+186D U+0020 | mapper |
| middle | ᠪᠥ | U+182A U+1825 | ᡴᡭ | U+1874 U+186D | mapper |
| tail | ᠪᠥ␠ | U+182A U+1825 U+0020 | ᡴᡭ␠ | U+1874 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠪᠥ᠋␠ | U+0020 U+182A U+1825 U+180B U+0020 | ␠ᡴᡭᡦ␠ | U+0020 U+1874 U+186D U+1866 U+0020 | mapper |
| middle | ᠪᠥ᠋ | U+182A U+1825 U+180B | ᡴᡭᡦ | U+1874 U+186D U+1866 | mapper |
| tail | ᠪᠥ᠋␠ | U+182A U+1825 U+180B U+0020 | ᡴᡭᡦ␠ | U+1874 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠪᠦ | U+0020 U+182A U+1826 | ␠ᡴᡭ | U+0020 U+1874 U+186D | mapper |
| isolated_or_bounded | ␠ᠪᠦ␠ | U+0020 U+182A U+1826 U+0020 | ␠ᡴᡭ␠ | U+0020 U+1874 U+186D U+0020 | mapper |
| middle | ᠪᠦ | U+182A U+1826 | ᡴᡭ | U+1874 U+186D | mapper |
| tail | ᠪᠦ␠ | U+182A U+1826 U+0020 | ᡴᡭ␠ | U+1874 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠪᠦ᠋␠ | U+0020 U+182A U+1826 U+180B U+0020 | ␠ᡴᡭᡦ␠ | U+0020 U+1874 U+186D U+1866 U+0020 | mapper |
| middle | ᠪᠦ᠋ | U+182A U+1826 U+180B | ᡴᡭᡦ | U+1874 U+186D U+1866 | mapper |
| tail | ᠪᠦ᠋␠ | U+182A U+1826 U+180B U+0020 | ᡴᡭᡦ␠ | U+1874 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠪᠧ | U+0020 U+182A U+1827 | ␠ᡳᢟᡦ | U+0020 U+1873 U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠪᠧ␠ | U+0020 U+182A U+1827 U+0020 | ␠ᡳᢟᡦ␠ | U+0020 U+1873 U+189F U+1866 U+0020 | mapper |
| middle | ᠪᠧ | U+182A U+1827 | ᡳᢟᡦ | U+1873 U+189F U+1866 | mapper |
| tail | ᠪᠧ␠ | U+182A U+1827 U+0020 | ᡳᢟᡦ␠ | U+1873 U+189F U+1866 U+0020 | mapper |

### CH

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠴ | U+0020 U+1834 | ␠ᢚ | U+0020 U+189A | mapper |
| isolated_or_bounded | ␠ᠴ␠ | U+0020 U+1834 U+0020 | ␠ᢚ␠ | U+0020 U+189A U+0020 | mapper |
| middle | ᠴ | U+1834 | ᢚ | U+189A | mapper |
| tail | ᠴ␠ | U+1834 U+0020 | ᢚ␠ | U+189A U+0020 | mapper |
| isolated_or_bounded | ␠ᠴᠣ␠ | U+0020 U+1834 U+1823 U+0020 | ␠ᢚᡳ␠ | U+0020 U+189A U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠴᠣ᠋␠ | U+0020 U+1834 U+1823 U+180B U+0020 | ␠ᢚᡭ␠ | U+0020 U+189A U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠴᠤ␠ | U+0020 U+1834 U+1824 U+0020 | ␠ᢚᡳ␠ | U+0020 U+189A U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠴᠤ᠋␠ | U+0020 U+1834 U+1824 U+180B U+0020 | ␠ᢚᡭ␠ | U+0020 U+189A U+186D U+0020 | mapper |
| head | ␠ᠴᠥ | U+0020 U+1834 U+1825 | ␠ᢚᡳ | U+0020 U+189A U+1873 | mapper |
| isolated_or_bounded | ␠ᠴᠥ␠ | U+0020 U+1834 U+1825 U+0020 | ␠ᢚᡳ␠ | U+0020 U+189A U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠴᠥ᠋␠ | U+0020 U+1834 U+1825 U+180B U+0020 | ␠ᢚᡭᡦ␠ | U+0020 U+189A U+186D U+1866 U+0020 | mapper |
| head | ␠ᠴᠦ | U+0020 U+1834 U+1826 | ␠ᢚᡳ | U+0020 U+189A U+1873 | mapper |
| isolated_or_bounded | ␠ᠴᠦ␠ | U+0020 U+1834 U+1826 U+0020 | ␠ᢚᡳ␠ | U+0020 U+189A U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠴᠦ᠋␠ | U+0020 U+1834 U+1826 U+180B U+0020 | ␠ᢚᡭᡦ␠ | U+0020 U+189A U+186D U+1866 U+0020 | mapper |

### D

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠳ | U+0020 U+1833 | ␠ᢙ | U+0020 U+1899 | mapper |
| isolated_or_bounded | ␠ᠳ␠ | U+0020 U+1833 U+0020 | ␠ᢙ␠ | U+0020 U+1899 U+0020 | mapper |
| middle | ᠳ | U+1833 | ᢙ | U+1899 | mapper |
| tail | ᠳ␠ | U+1833 U+0020 | ᢙ␠ | U+1899 U+0020 | mapper |
| head | ␠ᠳ᠋ | U+0020 U+1833 U+180B | ␠ᢘ᠋ | U+0020 U+1898 U+180B | mapper |
| middle | ᠳ᠋ | U+1833 U+180B | ᢘ᠋ | U+1898 U+180B | mapper |
| tail | ᠳ᠋␠ | U+1833 U+180B U+0020 | ᢘ᠋␠ | U+1898 U+180B U+0020 | mapper |
| head | ␠ᠳ᠋ᠠ | U+0020 U+1833 U+180B U+1820 | ␠ᢙᡧ | U+0020 U+1899 U+1867 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠠ␠ | U+0020 U+1833 U+180B U+1820 U+0020 | ␠ᢙᡧ␠ | U+0020 U+1899 U+1867 U+0020 | mapper |
| middle | ᠳ᠋ᠠ | U+1833 U+180B U+1820 | ᢙᡧ | U+1899 U+1867 | mapper |
| tail | ᠳ᠋ᠠ␠ | U+1833 U+180B U+1820 U+0020 | ᢙᡧ␠ | U+1899 U+1867 U+0020 | mapper |
| head | ␠ᠳ᠋ᠡ | U+0020 U+1833 U+180B U+1821 | ␠ᢙᡧ | U+0020 U+1899 U+1867 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠡ␠ | U+0020 U+1833 U+180B U+1821 U+0020 | ␠ᢙᡧ␠ | U+0020 U+1899 U+1867 U+0020 | mapper |
| middle | ᠳ᠋ᠡ | U+1833 U+180B U+1821 | ᢙᡧ | U+1899 U+1867 | mapper |
| tail | ᠳ᠋ᠡ␠ | U+1833 U+180B U+1821 U+0020 | ᢙᡧ␠ | U+1899 U+1867 U+0020 | mapper |
| head | ␠ᠳ᠋ᠢ | U+0020 U+1833 U+180B U+1822 | ␠ᢙᡫ | U+0020 U+1899 U+186B | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠢ␠ | U+0020 U+1833 U+180B U+1822 U+0020 | ␠ᢙᡫ␠ | U+0020 U+1899 U+186B U+0020 | mapper |
| middle | ᠳ᠋ᠢ | U+1833 U+180B U+1822 | ᢙᡫ | U+1899 U+186B | mapper |
| tail | ᠳ᠋ᠢ␠ | U+1833 U+180B U+1822 U+0020 | ᢙᡫ␠ | U+1899 U+186B U+0020 | mapper |
| head | ␠ᠳ᠋ᠣ | U+0020 U+1833 U+180B U+1823 | ␠ᢙᡳ | U+0020 U+1899 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠣ␠ | U+0020 U+1833 U+180B U+1823 U+0020 | ␠ᢙᡳ␠ | U+0020 U+1899 U+1873 U+0020 | mapper |
| middle | ᠳ᠋ᠣ | U+1833 U+180B U+1823 | ᢙᡳ | U+1899 U+1873 | mapper |
| tail | ᠳ᠋ᠣ␠ | U+1833 U+180B U+1823 U+0020 | ᢙᡳ␠ | U+1899 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠣ᠋␠ | U+0020 U+1833 U+180B U+1823 U+180B U+0020 | ␠ᢘᡭ␠ | U+0020 U+1898 U+186D U+0020 | mapper |
| head | ␠ᠳ᠋ᠤ | U+0020 U+1833 U+180B U+1824 | ␠ᢙᡳ | U+0020 U+1899 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠤ␠ | U+0020 U+1833 U+180B U+1824 U+0020 | ␠ᢙᡳ␠ | U+0020 U+1899 U+1873 U+0020 | mapper |
| middle | ᠳ᠋ᠤ | U+1833 U+180B U+1824 | ᢙᡳ | U+1899 U+1873 | mapper |
| tail | ᠳ᠋ᠤ␠ | U+1833 U+180B U+1824 U+0020 | ᢙᡳ␠ | U+1899 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠤ᠋␠ | U+0020 U+1833 U+180B U+1824 U+180B U+0020 | ␠ᢘᡭ␠ | U+0020 U+1898 U+186D U+0020 | mapper |
| head | ␠ᠳ᠋ᠥ | U+0020 U+1833 U+180B U+1825 | ␠ᢙᡳ | U+0020 U+1899 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠥ␠ | U+0020 U+1833 U+180B U+1825 U+0020 | ␠ᢙᡳ␠ | U+0020 U+1899 U+1873 U+0020 | mapper |
| middle | ᠳ᠋ᠥ | U+1833 U+180B U+1825 | ᢙᡳ | U+1899 U+1873 | mapper |
| tail | ᠳ᠋ᠥ␠ | U+1833 U+180B U+1825 U+0020 | ᢙᡳ␠ | U+1899 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠥ᠋␠ | U+0020 U+1833 U+180B U+1825 U+180B U+0020 | ␠ᢘᡭᡦ␠ | U+0020 U+1898 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠳ᠋ᠦ | U+0020 U+1833 U+180B U+1826 | ␠ᢙᡳ | U+0020 U+1899 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠦ␠ | U+0020 U+1833 U+180B U+1826 U+0020 | ␠ᢙᡳ␠ | U+0020 U+1899 U+1873 U+0020 | mapper |
| middle | ᠳ᠋ᠦ | U+1833 U+180B U+1826 | ᢙᡳ | U+1899 U+1873 | mapper |
| tail | ᠳ᠋ᠦ␠ | U+1833 U+180B U+1826 U+0020 | ᢙᡳ␠ | U+1899 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳ᠋ᠦ᠋␠ | U+0020 U+1833 U+180B U+1826 U+180B U+0020 | ␠ᢘᡭᡦ␠ | U+0020 U+1898 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠳᠠ | U+0020 U+1833 U+1820 | ␠ᢘᡧ | U+0020 U+1898 U+1867 | mapper |
| isolated_or_bounded | ␠ᠳᠠ␠ | U+0020 U+1833 U+1820 U+0020 | ␠ᢘᡧ␠ | U+0020 U+1898 U+1867 U+0020 | mapper |
| middle | ᠳᠠ | U+1833 U+1820 | ᢘᡧ | U+1898 U+1867 | mapper |
| tail | ᠳᠠ␠ | U+1833 U+1820 U+0020 | ᢘᡧ␠ | U+1898 U+1867 U+0020 | mapper |
| head | ␠ᠳᠡ | U+0020 U+1833 U+1821 | ␠ᢘᡧ | U+0020 U+1898 U+1867 | mapper |
| isolated_or_bounded | ␠ᠳᠡ␠ | U+0020 U+1833 U+1821 U+0020 | ␠ᢘᡧ␠ | U+0020 U+1898 U+1867 U+0020 | mapper |
| middle | ᠳᠡ | U+1833 U+1821 | ᢘᡧ | U+1898 U+1867 | mapper |
| tail | ᠳᠡ␠ | U+1833 U+1821 U+0020 | ᢘᡧ␠ | U+1898 U+1867 U+0020 | mapper |
| head | ␠ᠳᠢ | U+0020 U+1833 U+1822 | ␠ᢘᡫ | U+0020 U+1898 U+186B | mapper |
| isolated_or_bounded | ␠ᠳᠢ␠ | U+0020 U+1833 U+1822 U+0020 | ␠ᢘᡫ␠ | U+0020 U+1898 U+186B U+0020 | mapper |
| middle | ᠳᠢ | U+1833 U+1822 | ᢘᡫ | U+1898 U+186B | mapper |
| tail | ᠳᠢ␠ | U+1833 U+1822 U+0020 | ᢘᡫ␠ | U+1898 U+186B U+0020 | mapper |
| head | ␠ᠳᠣ | U+0020 U+1833 U+1823 | ␠ᢘᡳ | U+0020 U+1898 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳᠣ␠ | U+0020 U+1833 U+1823 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| middle | ᠳᠣ | U+1833 U+1823 | ᢘᡳ | U+1898 U+1873 | mapper |
| tail | ᠳᠣ␠ | U+1833 U+1823 U+0020 | ᢘᡳ␠ | U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳᠣ᠋␠ | U+0020 U+1833 U+1823 U+180B U+0020 | ␠ᢘᡭ␠ | U+0020 U+1898 U+186D U+0020 | mapper |
| head | ␠ᠳᠤ | U+0020 U+1833 U+1824 | ␠ᢘᡳ | U+0020 U+1898 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳᠤ␠ | U+0020 U+1833 U+1824 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| middle | ᠳᠤ | U+1833 U+1824 | ᢘᡳ | U+1898 U+1873 | mapper |
| tail | ᠳᠤ␠ | U+1833 U+1824 U+0020 | ᢘᡳ␠ | U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳᠤ᠋␠ | U+0020 U+1833 U+1824 U+180B U+0020 | ␠ᢘᡭ␠ | U+0020 U+1898 U+186D U+0020 | mapper |
| head | ␠ᠳᠥ | U+0020 U+1833 U+1825 | ␠ᢘᡳ | U+0020 U+1898 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳᠥ␠ | U+0020 U+1833 U+1825 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| middle | ᠳᠥ | U+1833 U+1825 | ᢘᡳ | U+1898 U+1873 | mapper |
| tail | ᠳᠥ␠ | U+1833 U+1825 U+0020 | ᢘᡳ␠ | U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳᠥ᠋␠ | U+0020 U+1833 U+1825 U+180B U+0020 | ␠ᢘᡭᡦ␠ | U+0020 U+1898 U+186D U+1866 U+0020 | mapper |
| middle | ᠳᠥ᠋ | U+1833 U+1825 U+180B | ᢘᡭᡦ | U+1898 U+186D U+1866 | mapper |
| middle | ᠳᠥ᠌ | U+1833 U+1825 U+180C | ᢘᡭᡬ᠌ | U+1898 U+186D U+186C U+180C | mapper |
| head | ␠ᠳᠦ | U+0020 U+1833 U+1826 | ␠ᢘᡳ | U+0020 U+1898 U+1873 | mapper |
| isolated_or_bounded | ␠ᠳᠦ␠ | U+0020 U+1833 U+1826 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| middle | ᠳᠦ | U+1833 U+1826 | ᢘᡳ | U+1898 U+1873 | mapper |
| tail | ᠳᠦ␠ | U+1833 U+1826 U+0020 | ᢘᡳ␠ | U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠳᠦ᠋␠ | U+0020 U+1833 U+1826 U+180B U+0020 | ␠ᢘᡭᡦ␠ | U+0020 U+1898 U+186D U+1866 U+0020 | mapper |
| middle | ᠳᠦ᠋ | U+1833 U+1826 U+180B | ᢘᡭᡦ | U+1898 U+186D U+1866 | mapper |
| middle | ᠳᠦ᠌ | U+1833 U+1826 U+180C | ᢘᡭᡬ᠌ | U+1898 U+186D U+186C U+180C | mapper |
| middle | ᠳᠭ | U+1833 U+182D | ᢘᢇ | U+1898 U+1887 | mapper |
| middle | ᠳᠭ᠎ | U+1833 U+182D U+180E | ᢘᡬᡨ᠎ | U+1898 U+186C U+1868 U+180E | chagh |
| middle | ᠳᠭ᠎ | U+1833 U+182D U+180E | ᢘᡬᡨ᠎ | U+1898 U+186C U+1868 U+180E | hundii |
| middle | ᠳᠭ᠎ | U+1833 U+182D U+180E | ᢘᡬᡨ᠎ | U+1898 U+186C U+1868 U+180E | saarmag |
| tail | ᠳᠭ᠎ᠠ␠ | U+1833 U+182D U+180E U+1820 U+0020 | ᢘᢉᡨ␠ | U+1898 U+1889 U+1868 U+0020 | mapper |
| middle | ᠳᠭᠠ | U+1833 U+182D U+1820 | ᢘᢉᡨ | U+1898 U+1889 U+1868 | mapper |
| tail | ᠳᠭᠠ␠ | U+1833 U+182D U+1820 U+0020 | ᢘᢉᡨ␠ | U+1898 U+1889 U+1868 U+0020 | mapper |
| middle | ᠳᠭᠡ | U+1833 U+182D U+1821 | ᢘᢊᡪᡨ | U+1898 U+188A U+186A U+1868 | mapper |
| tail | ᠳᠭᠡ␠ | U+1833 U+182D U+1821 U+0020 | ᢘᢊᡪᡨ␠ | U+1898 U+188A U+186A U+1868 U+0020 | mapper |
| middle | ᠳᠭᠢ | U+1833 U+182D U+1822 | ᢘᢊᡬᡦ | U+1898 U+188A U+186C U+1866 | mapper |
| tail | ᠳᠭᠢ␠ | U+1833 U+182D U+1822 U+0020 | ᢘᢊᡬᡦ␠ | U+1898 U+188A U+186C U+1866 U+0020 | mapper |
| middle | ᠳᠭᠣ | U+1833 U+182D U+1823 | ᢘᡱᡱᡳ | U+1898 U+1871 U+1871 U+1873 | mapper |
| tail | ᠳᠭᠣ␠ | U+1833 U+182D U+1823 U+0020 | ᢘᡱᡱᡳ␠ | U+1898 U+1871 U+1871 U+1873 U+0020 | mapper |
| tail | ᠳᠭᠣ᠋␠ | U+1833 U+182D U+1823 U+180B U+0020 | ᢘᡱᡱᡭ␠ | U+1898 U+1871 U+1871 U+186D U+0020 | mapper |
| middle | ᠳᠭᠤ | U+1833 U+182D U+1824 | ᢘᡱᡱᡳ | U+1898 U+1871 U+1871 U+1873 | mapper |
| tail | ᠳᠭᠤ␠ | U+1833 U+182D U+1824 U+0020 | ᢘᡱᡱᡳ␠ | U+1898 U+1871 U+1871 U+1873 U+0020 | mapper |
| tail | ᠳᠭᠤ᠋␠ | U+1833 U+182D U+1824 U+180B U+0020 | ᢘᡱᡱᡭ␠ | U+1898 U+1871 U+1871 U+186D U+0020 | mapper |
| middle | ᠳᠭᠥ | U+1833 U+182D U+1825 | ᢘᢋᡭ | U+1898 U+188B U+186D | mapper |
| tail | ᠳᠭᠥ␠ | U+1833 U+182D U+1825 U+0020 | ᢘᢋᡭ␠ | U+1898 U+188B U+186D U+0020 | mapper |
| middle | ᠳᠭᠥ᠌ | U+1833 U+182D U+1825 U+180C | ᢘᢋᡭ᠌ | U+1898 U+188B U+186D U+180C | mapper |
| middle | ᠳᠭᠦ | U+1833 U+182D U+1826 | ᢘᢋᡭ | U+1898 U+188B U+186D | mapper |
| tail | ᠳᠭᠦ␠ | U+1833 U+182D U+1826 U+0020 | ᢘᢋᡭ␠ | U+1898 U+188B U+186D U+0020 | mapper |
| middle | ᠳᠭᠦ᠌ | U+1833 U+182D U+1826 U+180C | ᢘᢋᡭ᠌ | U+1898 U+188B U+186D U+180C | mapper |

### E

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠡ | U+0020 U+1821 | ␠ᡥᡨ | U+0020 U+1865 U+1868 | mapper |
| isolated_or_bounded | ␠ᠡ␠ | U+0020 U+1821 U+0020 | ␠ᡥᡨ␠ | U+0020 U+1865 U+1868 U+0020 | mapper |
| middle | ᠡ | U+1821 | ᡥᡨ | U+1865 U+1868 | mapper |
| tail | ᠡ␠ | U+1821 U+0020 | ᡥᡨ␠ | U+1865 U+1868 U+0020 | mapper |

### EE

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠧ | U+0020 U+1827 | ␠ᡥᢟᡦ | U+0020 U+1865 U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠧ␠ | U+0020 U+1827 U+0020 | ␠ᡥᢟᡦ␠ | U+0020 U+1865 U+189F U+1866 U+0020 | mapper |
| middle | ᠧ | U+1827 | ᡥᢟᡦ | U+1865 U+189F U+1866 | mapper |
| tail | ᠧ␠ | U+1827 U+0020 | ᡥᢟᡦ␠ | U+1865 U+189F U+1866 U+0020 | mapper |

### F

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠹ | U+0020 U+1839 | ␠ᢡ | U+0020 U+18A1 | mapper |
| isolated_or_bounded | ␠ᠹ␠ | U+0020 U+1839 U+0020 | ␠ᢡ␠ | U+0020 U+18A1 U+0020 | mapper |
| middle | ᠹ | U+1839 | ᢡ | U+18A1 | mapper |
| tail | ᠹ␠ | U+1839 U+0020 | ᢡ␠ | U+18A1 U+0020 | mapper |
| head | ␠ᠹᠠ | U+0020 U+1839 U+1820 | ␠ᢡᡪᡨ | U+0020 U+18A1 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠹᠠ␠ | U+0020 U+1839 U+1820 U+0020 | ␠ᢡᡪᡨ␠ | U+0020 U+18A1 U+186A U+1868 U+0020 | mapper |
| middle | ᠹᠠ | U+1839 U+1820 | ᢡᡪᡨ | U+18A1 U+186A U+1868 | mapper |
| tail | ᠹᠠ␠ | U+1839 U+1820 U+0020 | ᢡᡪᡨ␠ | U+18A1 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠹᠡ | U+0020 U+1839 U+1821 | ␠ᢡᡪᡨ | U+0020 U+18A1 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠹᠡ␠ | U+0020 U+1839 U+1821 U+0020 | ␠ᢡᡪᡨ␠ | U+0020 U+18A1 U+186A U+1868 U+0020 | mapper |
| middle | ᠹᠡ | U+1839 U+1821 | ᢡᡪᡨ | U+18A1 U+186A U+1868 | mapper |
| tail | ᠹᠡ␠ | U+1839 U+1821 U+0020 | ᢡᡪᡨ␠ | U+18A1 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠹᠢ | U+0020 U+1839 U+1822 | ␠ᢡᡬᡦ | U+0020 U+18A1 U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠹᠢ␠ | U+0020 U+1839 U+1822 U+0020 | ␠ᢡᡬᡦ␠ | U+0020 U+18A1 U+186C U+1866 U+0020 | mapper |
| middle | ᠹᠢ | U+1839 U+1822 | ᢡᡬᡦ | U+18A1 U+186C U+1866 | mapper |
| tail | ᠹᠢ␠ | U+1839 U+1822 U+0020 | ᢡᡬᡦ␠ | U+18A1 U+186C U+1866 U+0020 | mapper |
| head | ␠ᠹᠣ | U+0020 U+1839 U+1823 | ␠ᢢᡭ | U+0020 U+18A2 U+186D | mapper |
| isolated_or_bounded | ␠ᠹᠣ␠ | U+0020 U+1839 U+1823 U+0020 | ␠ᢢᡭ␠ | U+0020 U+18A2 U+186D U+0020 | mapper |
| middle | ᠹᠣ | U+1839 U+1823 | ᢢᡭ | U+18A2 U+186D | mapper |
| tail | ᠹᠣ␠ | U+1839 U+1823 U+0020 | ᢢᡭ␠ | U+18A2 U+186D U+0020 | mapper |
| tail | ᠹᠣ᠋␠ | U+1839 U+1823 U+180B U+0020 | ᢢᡭ᠋␠ | U+18A2 U+186D U+180B U+0020 | mapper |
| head | ␠ᠹᠤ | U+0020 U+1839 U+1824 | ␠ᢢᡭ | U+0020 U+18A2 U+186D | mapper |
| isolated_or_bounded | ␠ᠹᠤ␠ | U+0020 U+1839 U+1824 U+0020 | ␠ᢢᡭ␠ | U+0020 U+18A2 U+186D U+0020 | mapper |
| middle | ᠹᠤ | U+1839 U+1824 | ᢢᡭ | U+18A2 U+186D | mapper |
| tail | ᠹᠤ␠ | U+1839 U+1824 U+0020 | ᢢᡭ␠ | U+18A2 U+186D U+0020 | mapper |
| tail | ᠹᠤ᠋␠ | U+1839 U+1824 U+180B U+0020 | ᢢᡭ᠋␠ | U+18A2 U+186D U+180B U+0020 | mapper |
| head | ␠ᠹᠥ | U+0020 U+1839 U+1825 | ␠ᢢᡭ | U+0020 U+18A2 U+186D | mapper |
| isolated_or_bounded | ␠ᠹᠥ␠ | U+0020 U+1839 U+1825 U+0020 | ␠ᢢᡭ␠ | U+0020 U+18A2 U+186D U+0020 | mapper |
| middle | ᠹᠥ | U+1839 U+1825 | ᢢᡭ | U+18A2 U+186D | mapper |
| tail | ᠹᠥ␠ | U+1839 U+1825 U+0020 | ᢢᡭ␠ | U+18A2 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠹᠥ᠋␠ | U+0020 U+1839 U+1825 U+180B U+0020 | ␠ᢢᡭᡦ␠ | U+0020 U+18A2 U+186D U+1866 U+0020 | mapper |
| middle | ᠹᠥ᠋ | U+1839 U+1825 U+180B | ᢢᡭᡦ | U+18A2 U+186D U+1866 | mapper |
| tail | ᠹᠥ᠋␠ | U+1839 U+1825 U+180B U+0020 | ᢢᡭᡦ␠ | U+18A2 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠹᠦ | U+0020 U+1839 U+1826 | ␠ᢢᡭ | U+0020 U+18A2 U+186D | mapper |
| isolated_or_bounded | ␠ᠹᠦ␠ | U+0020 U+1839 U+1826 U+0020 | ␠ᢢᡭ␠ | U+0020 U+18A2 U+186D U+0020 | mapper |
| middle | ᠹᠦ | U+1839 U+1826 | ᢢᡭ | U+18A2 U+186D | mapper |
| tail | ᠹᠦ␠ | U+1839 U+1826 U+0020 | ᢢᡭ␠ | U+18A2 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠹᠦ᠋␠ | U+0020 U+1839 U+1826 U+180B U+0020 | ␠ᢢᡭᡦ␠ | U+0020 U+18A2 U+186D U+1866 U+0020 | mapper |
| middle | ᠹᠦ᠋ | U+1839 U+1826 U+180B | ᢢᡭᡦ | U+18A2 U+186D U+1866 | mapper |
| tail | ᠹᠦ᠋␠ | U+1839 U+1826 U+180B U+0020 | ᢢᡭᡦ␠ | U+18A2 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠹᠧ | U+0020 U+1839 U+1827 | ␠ᢡᢟᡦ | U+0020 U+18A1 U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠹᠧ␠ | U+0020 U+1839 U+1827 U+0020 | ␠ᢡᢟᡦ␠ | U+0020 U+18A1 U+189F U+1866 U+0020 | mapper |
| middle | ᠹᠧ | U+1839 U+1827 | ᢡᢟᡦ | U+18A1 U+189F U+1866 | mapper |
| tail | ᠹᠧ␠ | U+1839 U+1827 U+0020 | ᢡᢟᡦ␠ | U+18A1 U+189F U+1866 U+0020 | mapper |

### FVS1

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠᠋ | U+0020 U+180B | ␠᠋ | U+0020 U+180B | mapper |
| isolated_or_bounded | ␠᠋␠ | U+0020 U+180B U+0020 | ␠᠋␠ | U+0020 U+180B U+0020 | mapper |
| middle | ᠋ | U+180B | ᠋ | U+180B | mapper |
| tail | ᠋␠ | U+180B U+0020 | ᠋␠ | U+180B U+0020 | mapper |

### FVS2

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠᠌ | U+0020 U+180C | ␠᠌ | U+0020 U+180C | mapper |
| isolated_or_bounded | ␠᠌␠ | U+0020 U+180C U+0020 | ␠᠌␠ | U+0020 U+180C U+0020 | mapper |
| middle | ᠌ | U+180C | ᠌ | U+180C | mapper |
| tail | ᠌␠ | U+180C U+0020 | ᠌␠ | U+180C U+0020 | mapper |

### FVS3

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠᠍ | U+0020 U+180D | ␠᠍ | U+0020 U+180D | mapper |
| isolated_or_bounded | ␠᠍␠ | U+0020 U+180D U+0020 | ␠᠍␠ | U+0020 U+180D U+0020 | mapper |
| middle | ᠍ | U+180D | ᠍ | U+180D | mapper |
| tail | ᠍␠ | U+180D U+0020 | ᠍␠ | U+180D U+0020 | mapper |
| middle | ᠍ᠢ | U+180D U+1822 | ᠍ᡫ | U+180D U+186B | mapper |

### G

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠭ | U+0020 U+182D | ␠ᢈ | U+0020 U+1888 | mapper |
| isolated_or_bounded | ␠ᠭ␠ | U+0020 U+182D U+0020 | ␠ᢈ␠ | U+0020 U+1888 U+0020 | mapper |
| middle | ᠭ | U+182D | ᢈ | U+1888 | chagh |
| middle | ᠭ | U+182D | ᢈ | U+1888 | hundii |
| middle | ᠭ | U+182D | ᢈ | U+1888 | saarmag |
| tail | ᠭ␠ | U+182D U+0020 | ᢈ␠ | U+1888 U+0020 | chagh |
| tail | ᠭ␠ | U+182D U+0020 | ᢈ␠ | U+1888 U+0020 | hundii |
| tail | ᠭ␠ | U+182D U+0020 | ᢈ␠ | U+1888 U+0020 | saarmag |
| tail | ᠭ᠌␠ | U+182D U+180C U+0020 | ᢊ᠌␠ | U+188A U+180C U+0020 | mapper |
| head | ␠ᠭ᠍ | U+0020 U+182D U+180D | ␠ᢊ᠍ | U+0020 U+188A U+180D | mapper |
| middle | ᠭ᠍ | U+182D U+180D | ᢊ᠍ | U+188A U+180D | mapper |
| tail | ᠭ᠍␠ | U+182D U+180D U+0020 | ᢊ᠍␠ | U+188A U+180D U+0020 | mapper |
| middle | ᠭ᠎ | U+182D U+180E | ᢊ᠎ | U+188A U+180E | chagh |
| middle | ᠭ᠎ | U+182D U+180E | ᢊ᠎ | U+188A U+180E | hundii |
| middle | ᠭ᠎ | U+182D U+180E | ᢊ᠎ | U+188A U+180E | saarmag |
| tail | ᠭ᠎␠ | U+182D U+180E U+0020 | ᢊ᠎␠ | U+188A U+180E U+0020 | chagh |
| tail | ᠭ᠎␠ | U+182D U+180E U+0020 | ᢊ᠎␠ | U+188A U+180E U+0020 | hundii |
| tail | ᠭ᠎␠ | U+182D U+180E U+0020 | ᢊ᠎␠ | U+188A U+180E U+0020 | saarmag |
| tail | ᠭ᠎ᠠ␠ | U+182D U+180E U+1820 U+0020 | ᢊᡨ␠ | U+188A U+1868 U+0020 | mapper |
| head | ␠ᠭᠠ | U+0020 U+182D U+1820 | ␠ᢈᡧ | U+0020 U+1888 U+1867 | mapper |
| isolated_or_bounded | ␠ᠭᠠ␠ | U+0020 U+182D U+1820 U+0020 | ␠ᢈᡧ␠ | U+0020 U+1888 U+1867 U+0020 | mapper |
| middle | ᠭᠠ | U+182D U+1820 | ᢈᡧ | U+1888 U+1867 | mapper |
| tail | ᠭᠠ␠ | U+182D U+1820 U+0020 | ᢈᡧ␠ | U+1888 U+1867 U+0020 | mapper |
| head | ␠ᠭᠡ | U+0020 U+182D U+1821 | ␠ᢊᡪᡨ | U+0020 U+188A U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠭᠡ␠ | U+0020 U+182D U+1821 U+0020 | ␠ᢊᡪᡨ␠ | U+0020 U+188A U+186A U+1868 U+0020 | mapper |
| middle | ᠭᠡ | U+182D U+1821 | ᢊᡪᡨ | U+188A U+186A U+1868 | mapper |
| tail | ᠭᠡ␠ | U+182D U+1821 U+0020 | ᢊᡪᡨ␠ | U+188A U+186A U+1868 U+0020 | mapper |
| head | ␠ᠭᠢ | U+0020 U+182D U+1822 | ␠ᢊᡬᡦ | U+0020 U+188A U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠭᠢ␠ | U+0020 U+182D U+1822 U+0020 | ␠ᢊᡬᡦ␠ | U+0020 U+188A U+186C U+1866 U+0020 | mapper |
| middle | ᠭᠢ | U+182D U+1822 | ᢊᡬᡦ | U+188A U+186C U+1866 | mapper |
| tail | ᠭᠢ␠ | U+182D U+1822 U+0020 | ᢊᡬᡦ␠ | U+188A U+186C U+1866 U+0020 | mapper |
| head | ␠ᠭᠣ | U+0020 U+182D U+1823 | ␠ᢈᡳ | U+0020 U+1888 U+1873 | mapper |
| isolated_or_bounded | ␠ᠭᠣ␠ | U+0020 U+182D U+1823 U+0020 | ␠ᢈᡳ␠ | U+0020 U+1888 U+1873 U+0020 | mapper |
| middle | ᠭᠣ | U+182D U+1823 | ᢈᡳ | U+1888 U+1873 | mapper |
| tail | ᠭᠣ␠ | U+182D U+1823 U+0020 | ᢈᡳ␠ | U+1888 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠭᠣ᠋␠ | U+0020 U+182D U+1823 U+180B U+0020 | ␠ᢈᡭ␠ | U+0020 U+1888 U+186D U+0020 | mapper |
| tail | ᠭᠣ᠋␠ | U+182D U+1823 U+180B U+0020 | ᢈᡭ␠ | U+1888 U+186D U+0020 | mapper |
| head | ␠ᠭᠤ | U+0020 U+182D U+1824 | ␠ᢈᡳ | U+0020 U+1888 U+1873 | mapper |
| isolated_or_bounded | ␠ᠭᠤ␠ | U+0020 U+182D U+1824 U+0020 | ␠ᢈᡳ␠ | U+0020 U+1888 U+1873 U+0020 | mapper |
| middle | ᠭᠤ | U+182D U+1824 | ᢈᡳ | U+1888 U+1873 | mapper |
| tail | ᠭᠤ␠ | U+182D U+1824 U+0020 | ᢈᡳ␠ | U+1888 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠭᠤ᠋␠ | U+0020 U+182D U+1824 U+180B U+0020 | ␠ᢈᡭ␠ | U+0020 U+1888 U+186D U+0020 | mapper |
| tail | ᠭᠤ᠋␠ | U+182D U+1824 U+180B U+0020 | ᢈᡭ␠ | U+1888 U+186D U+0020 | mapper |
| head | ␠ᠭᠥ | U+0020 U+182D U+1825 | ␠ᢋᡭ | U+0020 U+188B U+186D | mapper |
| isolated_or_bounded | ␠ᠭᠥ␠ | U+0020 U+182D U+1825 U+0020 | ␠ᢋᡭ␠ | U+0020 U+188B U+186D U+0020 | mapper |
| middle | ᠭᠥ | U+182D U+1825 | ᢋᡭ | U+188B U+186D | mapper |
| tail | ᠭᠥ␠ | U+182D U+1825 U+0020 | ᢋᡭ␠ | U+188B U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠭᠥ᠋␠ | U+0020 U+182D U+1825 U+180B U+0020 | ␠ᢋᡭᡦ␠ | U+0020 U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠭᠥ᠋ | U+182D U+1825 U+180B | ᢋᡭᡦ | U+188B U+186D U+1866 | mapper |
| tail | ᠭᠥ᠋␠ | U+182D U+1825 U+180B U+0020 | ᢋᡭᡦ␠ | U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠭᠥ᠌ | U+182D U+1825 U+180C | ᢋᡭᡬ᠌ | U+188B U+186D U+186C U+180C | mapper |
| head | ␠ᠭᠦ | U+0020 U+182D U+1826 | ␠ᢋᡭ | U+0020 U+188B U+186D | mapper |
| isolated_or_bounded | ␠ᠭᠦ␠ | U+0020 U+182D U+1826 U+0020 | ␠ᢋᡭ␠ | U+0020 U+188B U+186D U+0020 | mapper |
| middle | ᠭᠦ | U+182D U+1826 | ᢋᡭ | U+188B U+186D | mapper |
| tail | ᠭᠦ␠ | U+182D U+1826 U+0020 | ᢋᡭ␠ | U+188B U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠭᠦ᠋␠ | U+0020 U+182D U+1826 U+180B U+0020 | ␠ᢋᡭᡦ␠ | U+0020 U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠭᠦ᠋ | U+182D U+1826 U+180B | ᢋᡭᡦ | U+188B U+186D U+1866 | mapper |
| tail | ᠭᠦ᠋␠ | U+182D U+1826 U+180B U+0020 | ᢋᡭᡦ␠ | U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠭᠦ᠌ | U+182D U+1826 U+180C | ᢋᡭᡬ᠌ | U+188B U+186D U+186C U+180C | mapper |
| head | ␠ᠭᠧ | U+0020 U+182D U+1827 | ␠ᢊᢟᡦ | U+0020 U+188A U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠭᠧ␠ | U+0020 U+182D U+1827 U+0020 | ␠ᢊᢟᡦ␠ | U+0020 U+188A U+189F U+1866 U+0020 | mapper |
| middle | ᠭᠧ | U+182D U+1827 | ᢊᢟᡦ | U+188A U+189F U+1866 | mapper |
| tail | ᠭᠧ␠ | U+182D U+1827 U+0020 | ᢊᢟᡦ␠ | U+188A U+189F U+1866 U+0020 | mapper |

### H

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠬ | U+0020 U+182C | ␠ᡸ | U+0020 U+1878 | mapper |
| isolated_or_bounded | ␠ᠬ␠ | U+0020 U+182C U+0020 | ␠ᡸ␠ | U+0020 U+1878 U+0020 | mapper |
| middle | ᠬ | U+182C | ᡸ | U+1878 | chagh |
| middle | ᠬ | U+182C | ᡸ | U+1878 | hundii |
| middle | ᠬ | U+182C | ᡸ | U+1878 | saarmag |
| tail | ᠬ␠ | U+182C U+0020 | ᡸ␠ | U+1878 U+0020 | mapper |
| tail | ᠬ᠌␠ | U+182C U+180C U+0020 | ᢊ᠌␠ | U+188A U+180C U+0020 | mapper |
| head | ␠ᠬ᠍ | U+0020 U+182C U+180D | ␠ᢊ᠍ | U+0020 U+188A U+180D | mapper |
| middle | ᠬ᠍ | U+182C U+180D | ᢊ᠍ | U+188A U+180D | mapper |
| tail | ᠬ᠍␠ | U+182C U+180D U+0020 | ᢊ᠍␠ | U+188A U+180D U+0020 | mapper |
| middle | ᠬ᠎ | U+182C U+180E | ᢊ᠎ | U+188A U+180E | chagh |
| middle | ᠬ᠎ | U+182C U+180E | ᢊ᠎ | U+188A U+180E | hundii |
| middle | ᠬ᠎ | U+182C U+180E | ᢊ᠎ | U+188A U+180E | saarmag |
| tail | ᠬ᠎ᠠ␠ | U+182C U+180E U+1820 U+0020 | ᢊᡨ␠ | U+188A U+1868 U+0020 | mapper |
| head | ␠ᠬᠠ | U+0020 U+182C U+1820 | ␠ᡸᡧ | U+0020 U+1878 U+1867 | mapper |
| isolated_or_bounded | ␠ᠬᠠ␠ | U+0020 U+182C U+1820 U+0020 | ␠ᡸᡧ␠ | U+0020 U+1878 U+1867 U+0020 | mapper |
| head | ␠ᠬᠡ | U+0020 U+182C U+1821 | ␠ᢊᡪᡨ | U+0020 U+188A U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠬᠡ␠ | U+0020 U+182C U+1821 U+0020 | ␠ᢊᡪᡨ␠ | U+0020 U+188A U+186A U+1868 U+0020 | mapper |
| middle | ᠬᠡ | U+182C U+1821 | ᢊᡪᡨ | U+188A U+186A U+1868 | mapper |
| tail | ᠬᠡ␠ | U+182C U+1821 U+0020 | ᢊᡪᡨ␠ | U+188A U+186A U+1868 U+0020 | mapper |
| head | ␠ᠬᠢ | U+0020 U+182C U+1822 | ␠ᢊᡬᡦ | U+0020 U+188A U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠬᠢ␠ | U+0020 U+182C U+1822 U+0020 | ␠ᢊᡬᡦ␠ | U+0020 U+188A U+186C U+1866 U+0020 | mapper |
| middle | ᠬᠢ | U+182C U+1822 | ᢊᡬᡦ | U+188A U+186C U+1866 | mapper |
| tail | ᠬᠢ␠ | U+182C U+1822 U+0020 | ᢊᡬᡦ␠ | U+188A U+186C U+1866 U+0020 | mapper |
| head | ␠ᠬᠣ | U+0020 U+182C U+1823 | ␠ᡸᡳ | U+0020 U+1878 U+1873 | mapper |
| isolated_or_bounded | ␠ᠬᠣ␠ | U+0020 U+182C U+1823 U+0020 | ␠ᡸᡳ␠ | U+0020 U+1878 U+1873 U+0020 | mapper |
| middle | ᠬᠣ | U+182C U+1823 | ᡸᡳ | U+1878 U+1873 | mapper |
| tail | ᠬᠣ␠ | U+182C U+1823 U+0020 | ᡸᡳ␠ | U+1878 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠬᠣ᠋␠ | U+0020 U+182C U+1823 U+180B U+0020 | ␠ᡸᡭ␠ | U+0020 U+1878 U+186D U+0020 | mapper |
| tail | ᠬᠣ᠋␠ | U+182C U+1823 U+180B U+0020 | ᡸᡭ␠ | U+1878 U+186D U+0020 | mapper |
| head | ␠ᠬᠤ | U+0020 U+182C U+1824 | ␠ᡸᡳ | U+0020 U+1878 U+1873 | mapper |
| isolated_or_bounded | ␠ᠬᠤ␠ | U+0020 U+182C U+1824 U+0020 | ␠ᡸᡳ␠ | U+0020 U+1878 U+1873 U+0020 | mapper |
| middle | ᠬᠤ | U+182C U+1824 | ᡸᡳ | U+1878 U+1873 | mapper |
| tail | ᠬᠤ␠ | U+182C U+1824 U+0020 | ᡸᡳ␠ | U+1878 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠬᠤ᠋␠ | U+0020 U+182C U+1824 U+180B U+0020 | ␠ᡸᡭ␠ | U+0020 U+1878 U+186D U+0020 | mapper |
| tail | ᠬᠤ᠋␠ | U+182C U+1824 U+180B U+0020 | ᡸᡭ␠ | U+1878 U+186D U+0020 | mapper |
| head | ␠ᠬᠥ | U+0020 U+182C U+1825 | ␠ᢋᡭ | U+0020 U+188B U+186D | mapper |
| isolated_or_bounded | ␠ᠬᠥ␠ | U+0020 U+182C U+1825 U+0020 | ␠ᢋᡭ␠ | U+0020 U+188B U+186D U+0020 | mapper |
| middle | ᠬᠥ | U+182C U+1825 | ᢋᡭ | U+188B U+186D | mapper |
| tail | ᠬᠥ␠ | U+182C U+1825 U+0020 | ᢋᡭ␠ | U+188B U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠬᠥ᠋␠ | U+0020 U+182C U+1825 U+180B U+0020 | ␠ᢋᡭᡦ␠ | U+0020 U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠬᠥ᠋ | U+182C U+1825 U+180B | ᢋᡭᡦ | U+188B U+186D U+1866 | mapper |
| tail | ᠬᠥ᠋␠ | U+182C U+1825 U+180B U+0020 | ᢋᡭᡦ␠ | U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠬᠥ᠌ | U+182C U+1825 U+180C | ᢋᡭᡬ᠌ | U+188B U+186D U+186C U+180C | mapper |
| head | ␠ᠬᠦ | U+0020 U+182C U+1826 | ␠ᢋᡭ | U+0020 U+188B U+186D | mapper |
| isolated_or_bounded | ␠ᠬᠦ␠ | U+0020 U+182C U+1826 U+0020 | ␠ᢋᡭ␠ | U+0020 U+188B U+186D U+0020 | mapper |
| middle | ᠬᠦ | U+182C U+1826 | ᢋᡭ | U+188B U+186D | mapper |
| tail | ᠬᠦ␠ | U+182C U+1826 U+0020 | ᢋᡭ␠ | U+188B U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠬᠦ᠋␠ | U+0020 U+182C U+1826 U+180B U+0020 | ␠ᢋᡭᡦ␠ | U+0020 U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠬᠦ᠋ | U+182C U+1826 U+180B | ᢋᡭᡦ | U+188B U+186D U+1866 | mapper |
| tail | ᠬᠦ᠋␠ | U+182C U+1826 U+180B U+0020 | ᢋᡭᡦ␠ | U+188B U+186D U+1866 U+0020 | mapper |
| middle | ᠬᠦ᠌ | U+182C U+1826 U+180C | ᢋᡭᡬ᠌ | U+188B U+186D U+186C U+180C | mapper |
| head | ␠ᠬᠧ | U+0020 U+182C U+1827 | ␠ᢊᢟᡦ | U+0020 U+188A U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠬᠧ␠ | U+0020 U+182C U+1827 U+0020 | ␠ᢊᢟᡦ␠ | U+0020 U+188A U+189F U+1866 U+0020 | mapper |
| middle | ᠬᠧ | U+182C U+1827 | ᢊᢟᡦ | U+188A U+189F U+1866 | mapper |
| tail | ᠬᠧ␠ | U+182C U+1827 U+0020 | ᢊᢟᡦ␠ | U+188A U+189F U+1866 U+0020 | mapper |

### HH

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠾ | U+0020 U+183E | ␠ᡥᢨ | U+0020 U+1865 U+18A8 | mapper |
| isolated_or_bounded | ␠ᠾ␠ | U+0020 U+183E U+0020 | ␠ᡥᢨ␠ | U+0020 U+1865 U+18A8 U+0020 | mapper |
| middle | ᠾ | U+183E | ᡥᢨ | U+1865 U+18A8 | mapper |
| tail | ᠾ␠ | U+183E U+0020 | ᡥᢨ␠ | U+1865 U+18A8 U+0020 | mapper |
| isolated_or_bounded | ␠ᠾᠣ␠ | U+0020 U+183E U+1823 U+0020 | ␠ᡥᢨᡳ␠ | U+0020 U+1865 U+18A8 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠾᠣ᠋␠ | U+0020 U+183E U+1823 U+180B U+0020 | ␠ᡥᢨᡭ␠ | U+0020 U+1865 U+18A8 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠾᠤ␠ | U+0020 U+183E U+1824 U+0020 | ␠ᡥᢨᡳ␠ | U+0020 U+1865 U+18A8 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠾᠤ᠋␠ | U+0020 U+183E U+1824 U+180B U+0020 | ␠ᡥᢨᡭ␠ | U+0020 U+1865 U+18A8 U+186D U+0020 | mapper |
| head | ␠ᠾᠥ | U+0020 U+183E U+1825 | ␠ᡥᢨᡳ | U+0020 U+1865 U+18A8 U+1873 | mapper |
| isolated_or_bounded | ␠ᠾᠥ␠ | U+0020 U+183E U+1825 U+0020 | ␠ᡥᢨᡳ␠ | U+0020 U+1865 U+18A8 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠾᠥ᠋␠ | U+0020 U+183E U+1825 U+180B U+0020 | ␠ᡥᢨᡭᡦ␠ | U+0020 U+1865 U+18A8 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠾᠦ | U+0020 U+183E U+1826 | ␠ᡥᢨᡳ | U+0020 U+1865 U+18A8 U+1873 | mapper |
| isolated_or_bounded | ␠ᠾᠦ␠ | U+0020 U+183E U+1826 U+0020 | ␠ᡥᢨᡳ␠ | U+0020 U+1865 U+18A8 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠾᠦ᠋␠ | U+0020 U+183E U+1826 U+180B U+0020 | ␠ᡥᢨᡭᡦ␠ | U+0020 U+1865 U+18A8 U+186D U+1866 U+0020 | mapper |

### I

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠢ | U+0020 U+1822 | ␠ᡥᡫ | U+0020 U+1865 U+186B | mapper |
| isolated_or_bounded | ␠ᠢ␠ | U+0020 U+1822 U+0020 | ␠ᡥᡫ␠ | U+0020 U+1865 U+186B U+0020 | mapper |
| middle | ᠢ | U+1822 | ᡥᡫ | U+1865 U+186B | mapper |
| tail | ᠢ␠ | U+1822 U+0020 | ᡥᡫ␠ | U+1865 U+186B U+0020 | mapper |
| head | ␠ᠢ᠋ | U+0020 U+1822 U+180B | ␠ᡫ | U+0020 U+186B | mapper |
| isolated_or_bounded | ␠ᠢ᠋␠ | U+0020 U+1822 U+180B U+0020 | ␠ᡫ␠ | U+0020 U+186B U+0020 | mapper |
| middle | ᠢ᠌ | U+1822 U+180C | ᡥᡬ᠌ | U+1865 U+186C U+180C | mapper |
| middle | ᠢ᠍ | U+1822 U+180D | ᡥᡬ᠍ | U+1865 U+186C U+180D | mapper |
| middle | ᠢ᠎ | U+1822 U+180E | ᡥᡬ᠎ | U+1865 U+186C U+180E | mapper |
| tail | ᠢ᠎␠ | U+1822 U+180E U+0020 | ᡥᡬ᠎␠ | U+1865 U+186C U+180E U+0020 | mapper |

### J

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠵ | U+0020 U+1835 | ␠ᡬ | U+0020 U+186C | mapper |
| isolated_or_bounded | ␠ᠵ␠ | U+0020 U+1835 U+0020 | ␠ᡬ␠ | U+0020 U+186C U+0020 | mapper |
| middle | ᠵ | U+1835 | ᡬ | U+186C | mapper |
| tail | ᠵ␠ | U+1835 U+0020 | ᡬ␠ | U+186C U+0020 | mapper |
| head | ␠ᠵ᠎ | U+0020 U+1835 U+180E | ␠ᡫ | U+0020 U+186B | mapper |
| isolated_or_bounded | ␠ᠵ᠎␠ | U+0020 U+1835 U+180E U+0020 | ␠ᡫ␠ | U+0020 U+186B U+0020 | mapper |
| isolated_or_bounded | ␠ᠵ᠎ᠠ␠ | U+0020 U+1835 U+180E U+1820 U+0020 | ␠ᡫᡨ␠ | U+0020 U+186B U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠵ᠎ᠡ␠ | U+0020 U+1835 U+180E U+1821 U+0020 | ␠ᡫᡨ␠ | U+0020 U+186B U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠵᠣ␠ | U+0020 U+1835 U+1823 U+0020 | ␠ᡬᡳ␠ | U+0020 U+186C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠵᠣ᠋␠ | U+0020 U+1835 U+1823 U+180B U+0020 | ␠ᡬᡭ␠ | U+0020 U+186C U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠵᠤ␠ | U+0020 U+1835 U+1824 U+0020 | ␠ᡬᡳ␠ | U+0020 U+186C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠵᠤ᠋␠ | U+0020 U+1835 U+1824 U+180B U+0020 | ␠ᡬᡭ␠ | U+0020 U+186C U+186D U+0020 | mapper |
| head | ␠ᠵᠥ | U+0020 U+1835 U+1825 | ␠ᡬᡳ | U+0020 U+186C U+1873 | mapper |
| isolated_or_bounded | ␠ᠵᠥ␠ | U+0020 U+1835 U+1825 U+0020 | ␠ᡬᡳ␠ | U+0020 U+186C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠵᠥ᠋␠ | U+0020 U+1835 U+1825 U+180B U+0020 | ␠ᡬᡭᡦ␠ | U+0020 U+186C U+186D U+1866 U+0020 | mapper |
| head | ␠ᠵᠦ | U+0020 U+1835 U+1826 | ␠ᡬᡳ | U+0020 U+186C U+1873 | mapper |
| isolated_or_bounded | ␠ᠵᠦ␠ | U+0020 U+1835 U+1826 U+0020 | ␠ᡬᡳ␠ | U+0020 U+186C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠵᠦ᠋␠ | U+0020 U+1835 U+1826 U+180B U+0020 | ␠ᡬᡭᡦ␠ | U+0020 U+186C U+186D U+1866 U+0020 | mapper |

### K

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠺ | U+0020 U+183A | ␠ᢤ | U+0020 U+18A4 | mapper |
| isolated_or_bounded | ␠ᠺ␠ | U+0020 U+183A U+0020 | ␠ᢤ␠ | U+0020 U+18A4 U+0020 | mapper |
| middle | ᠺ | U+183A | ᢤ | U+18A4 | mapper |
| tail | ᠺ␠ | U+183A U+0020 | ᢤ␠ | U+18A4 U+0020 | mapper |
| head | ␠ᠺᠠ | U+0020 U+183A U+1820 | ␠ᢤᡪᡨ | U+0020 U+18A4 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠺᠠ␠ | U+0020 U+183A U+1820 U+0020 | ␠ᢤᡪᡨ␠ | U+0020 U+18A4 U+186A U+1868 U+0020 | mapper |
| middle | ᠺᠠ | U+183A U+1820 | ᢤᡪᡨ | U+18A4 U+186A U+1868 | mapper |
| tail | ᠺᠠ␠ | U+183A U+1820 U+0020 | ᢤᡪᡨ␠ | U+18A4 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠺᠡ | U+0020 U+183A U+1821 | ␠ᢤᡪᡨ | U+0020 U+18A4 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠺᠡ␠ | U+0020 U+183A U+1821 U+0020 | ␠ᢤᡪᡨ␠ | U+0020 U+18A4 U+186A U+1868 U+0020 | mapper |
| middle | ᠺᠡ | U+183A U+1821 | ᢤᡪᡨ | U+18A4 U+186A U+1868 | mapper |
| tail | ᠺᠡ␠ | U+183A U+1821 U+0020 | ᢤᡪᡨ␠ | U+18A4 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠺᠢ | U+0020 U+183A U+1822 | ␠ᢤᡬᡦ | U+0020 U+18A4 U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠺᠢ␠ | U+0020 U+183A U+1822 U+0020 | ␠ᢤᡬᡦ␠ | U+0020 U+18A4 U+186C U+1866 U+0020 | mapper |
| middle | ᠺᠢ | U+183A U+1822 | ᢤᡬᡦ | U+18A4 U+186C U+1866 | mapper |
| tail | ᠺᠢ␠ | U+183A U+1822 U+0020 | ᢤᡬᡦ␠ | U+18A4 U+186C U+1866 U+0020 | mapper |
| head | ␠ᠺᠣ | U+0020 U+183A U+1823 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠺᠣ␠ | U+0020 U+183A U+1823 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠺᠣ | U+183A U+1823 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠺᠣ␠ | U+183A U+1823 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| head | ␠ᠺᠤ | U+0020 U+183A U+1824 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠺᠤ␠ | U+0020 U+183A U+1824 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠺᠤ | U+183A U+1824 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠺᠤ␠ | U+183A U+1824 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| head | ␠ᠺᠥ | U+0020 U+183A U+1825 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠺᠥ␠ | U+0020 U+183A U+1825 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠺᠥ | U+183A U+1825 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠺᠥ␠ | U+183A U+1825 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠺᠥ᠋␠ | U+0020 U+183A U+1825 U+180B U+0020 | ␠ᢥᡭᡦ␠ | U+0020 U+18A5 U+186D U+1866 U+0020 | mapper |
| middle | ᠺᠥ᠋ | U+183A U+1825 U+180B | ᢥᡭᡦ | U+18A5 U+186D U+1866 | mapper |
| head | ␠ᠺᠦ | U+0020 U+183A U+1826 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠺᠦ␠ | U+0020 U+183A U+1826 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠺᠦ | U+183A U+1826 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠺᠦ␠ | U+183A U+1826 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠺᠦ᠋␠ | U+0020 U+183A U+1826 U+180B U+0020 | ␠ᢥᡭᡦ␠ | U+0020 U+18A5 U+186D U+1866 U+0020 | mapper |
| middle | ᠺᠦ᠋ | U+183A U+1826 U+180B | ᢥᡭᡦ | U+18A5 U+186D U+1866 | mapper |
| head | ␠ᠺᠧ | U+0020 U+183A U+1827 | ␠ᢤᢟᡦ | U+0020 U+18A4 U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠺᠧ␠ | U+0020 U+183A U+1827 U+0020 | ␠ᢤᢟᡦ␠ | U+0020 U+18A4 U+189F U+1866 U+0020 | mapper |
| middle | ᠺᠧ | U+183A U+1827 | ᢤᢟᡦ | U+18A4 U+189F U+1866 | mapper |
| tail | ᠺᠧ␠ | U+183A U+1827 U+0020 | ᢤᢟᡦ␠ | U+18A4 U+189F U+1866 U+0020 | mapper |

### KH

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠻ | U+0020 U+183B | ␠ᢤ | U+0020 U+18A4 | mapper |
| isolated_or_bounded | ␠ᠻ␠ | U+0020 U+183B U+0020 | ␠ᢤ␠ | U+0020 U+18A4 U+0020 | mapper |
| middle | ᠻ | U+183B | ᢤ | U+18A4 | mapper |
| tail | ᠻ␠ | U+183B U+0020 | ᢤ␠ | U+18A4 U+0020 | mapper |
| head | ␠ᠻᠠ | U+0020 U+183B U+1820 | ␠ᢤᡪᡨ | U+0020 U+18A4 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠻᠠ␠ | U+0020 U+183B U+1820 U+0020 | ␠ᢤᡪᡨ␠ | U+0020 U+18A4 U+186A U+1868 U+0020 | mapper |
| middle | ᠻᠠ | U+183B U+1820 | ᢤᡪᡨ | U+18A4 U+186A U+1868 | mapper |
| tail | ᠻᠠ␠ | U+183B U+1820 U+0020 | ᢤᡪᡨ␠ | U+18A4 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠻᠡ | U+0020 U+183B U+1821 | ␠ᢤᡪᡨ | U+0020 U+18A4 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠻᠡ␠ | U+0020 U+183B U+1821 U+0020 | ␠ᢤᡪᡨ␠ | U+0020 U+18A4 U+186A U+1868 U+0020 | mapper |
| middle | ᠻᠡ | U+183B U+1821 | ᢤᡪᡨ | U+18A4 U+186A U+1868 | mapper |
| tail | ᠻᠡ␠ | U+183B U+1821 U+0020 | ᢤᡪᡨ␠ | U+18A4 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠻᠢ | U+0020 U+183B U+1822 | ␠ᢤᡬᡦ | U+0020 U+18A4 U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠻᠢ␠ | U+0020 U+183B U+1822 U+0020 | ␠ᢤᡬᡦ␠ | U+0020 U+18A4 U+186C U+1866 U+0020 | mapper |
| middle | ᠻᠢ | U+183B U+1822 | ᢤᡬᡦ | U+18A4 U+186C U+1866 | mapper |
| tail | ᠻᠢ␠ | U+183B U+1822 U+0020 | ᢤᡬᡦ␠ | U+18A4 U+186C U+1866 U+0020 | mapper |
| head | ␠ᠻᠣ | U+0020 U+183B U+1823 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠻᠣ␠ | U+0020 U+183B U+1823 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠻᠣ | U+183B U+1823 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠻᠣ␠ | U+183B U+1823 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| head | ␠ᠻᠤ | U+0020 U+183B U+1824 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠻᠤ␠ | U+0020 U+183B U+1824 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠻᠤ | U+183B U+1824 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠻᠤ␠ | U+183B U+1824 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| head | ␠ᠻᠥ | U+0020 U+183B U+1825 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠻᠥ␠ | U+0020 U+183B U+1825 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠻᠥ | U+183B U+1825 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠻᠥ␠ | U+183B U+1825 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠻᠥ᠋␠ | U+0020 U+183B U+1825 U+180B U+0020 | ␠ᢥᡭᡦ␠ | U+0020 U+18A5 U+186D U+1866 U+0020 | mapper |
| middle | ᠻᠥ᠋ | U+183B U+1825 U+180B | ᢥᡭᡦ | U+18A5 U+186D U+1866 | mapper |
| head | ␠ᠻᠦ | U+0020 U+183B U+1826 | ␠ᢥᡭ | U+0020 U+18A5 U+186D | mapper |
| isolated_or_bounded | ␠ᠻᠦ␠ | U+0020 U+183B U+1826 U+0020 | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | mapper |
| middle | ᠻᠦ | U+183B U+1826 | ᢥᡭ | U+18A5 U+186D | mapper |
| tail | ᠻᠦ␠ | U+183B U+1826 U+0020 | ᢥᡭ␠ | U+18A5 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠻᠦ᠋␠ | U+0020 U+183B U+1826 U+180B U+0020 | ␠ᢥᡭᡦ␠ | U+0020 U+18A5 U+186D U+1866 U+0020 | mapper |
| middle | ᠻᠦ᠋ | U+183B U+1826 U+180B | ᢥᡭᡦ | U+18A5 U+186D U+1866 | mapper |
| head | ␠ᠻᠧ | U+0020 U+183B U+1827 | ␠ᢤᢟᡦ | U+0020 U+18A4 U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠻᠧ␠ | U+0020 U+183B U+1827 U+0020 | ␠ᢤᢟᡦ␠ | U+0020 U+18A4 U+189F U+1866 U+0020 | mapper |
| middle | ᠻᠧ | U+183B U+1827 | ᢤᢟᡦ | U+18A4 U+189F U+1866 | mapper |
| tail | ᠻᠧ␠ | U+183B U+1827 U+0020 | ᢤᢟᡦ␠ | U+18A4 U+189F U+1866 U+0020 | mapper |

### L

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠯ | U+0020 U+182F | ␠ᢏ | U+0020 U+188F | mapper |
| isolated_or_bounded | ␠ᠯ␠ | U+0020 U+182F U+0020 | ␠ᢏ␠ | U+0020 U+188F U+0020 | mapper |
| middle | ᠯ | U+182F | ᢏ | U+188F | mapper |
| tail | ᠯ␠ | U+182F U+0020 | ᢏ␠ | U+188F U+0020 | mapper |
| isolated_or_bounded | ␠ᠯ᠎␠ | U+0020 U+182F U+180E U+0020 | ␠ᢏ␠ | U+0020 U+188F U+0020 | mapper |
| middle | ᠯ᠎ | U+182F U+180E | ᢏ | U+188F | mapper |
| tail | ᠯ᠎␠ | U+182F U+180E U+0020 | ᢏ␠ | U+188F U+0020 | mapper |
| tail | ᠯ᠎ᠠ␠ | U+182F U+180E U+1820 U+0020 | ᢏᡨ␠ | U+188F U+1868 U+0020 | mapper |
| tail | ᠯ᠎ᠡ␠ | U+182F U+180E U+1821 U+0020 | ᢏᡨ␠ | U+188F U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠯᠣ␠ | U+0020 U+182F U+1823 U+0020 | ␠ᢏᡳ␠ | U+0020 U+188F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠯᠣ᠋␠ | U+0020 U+182F U+1823 U+180B U+0020 | ␠ᢏᡭ␠ | U+0020 U+188F U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠯᠤ␠ | U+0020 U+182F U+1824 U+0020 | ␠ᢏᡳ␠ | U+0020 U+188F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠯᠤ᠋␠ | U+0020 U+182F U+1824 U+180B U+0020 | ␠ᢏᡭ␠ | U+0020 U+188F U+186D U+0020 | mapper |
| head | ␠ᠯᠥ | U+0020 U+182F U+1825 | ␠ᢏᡳ | U+0020 U+188F U+1873 | mapper |
| isolated_or_bounded | ␠ᠯᠥ␠ | U+0020 U+182F U+1825 U+0020 | ␠ᢏᡳ␠ | U+0020 U+188F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠯᠥ᠋␠ | U+0020 U+182F U+1825 U+180B U+0020 | ␠ᢏᡭᡦ␠ | U+0020 U+188F U+186D U+1866 U+0020 | mapper |
| head | ␠ᠯᠦ | U+0020 U+182F U+1826 | ␠ᢏᡳ | U+0020 U+188F U+1873 | mapper |
| isolated_or_bounded | ␠ᠯᠦ␠ | U+0020 U+182F U+1826 U+0020 | ␠ᢏᡳ␠ | U+0020 U+188F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠯᠦ᠋␠ | U+0020 U+182F U+1826 U+180B U+0020 | ␠ᢏᡭᡦ␠ | U+0020 U+188F U+186D U+1866 U+0020 | mapper |

### M

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠮ | U+0020 U+182E | ␠ᢌ | U+0020 U+188C | mapper |
| isolated_or_bounded | ␠ᠮ␠ | U+0020 U+182E U+0020 | ␠ᢌ␠ | U+0020 U+188C U+0020 | mapper |
| middle | ᠮ | U+182E | ᢌ | U+188C | mapper |
| tail | ᠮ␠ | U+182E U+0020 | ᢌ␠ | U+188C U+0020 | mapper |
| middle | ᠮ᠎ | U+182E U+180E | ᢌ᠎ | U+188C U+180E | mapper |
| tail | ᠮ᠎ᠠ␠ | U+182E U+180E U+1820 U+0020 | ᢌᡨ␠ | U+188C U+1868 U+0020 | mapper |
| tail | ᠮ᠎ᠡ␠ | U+182E U+180E U+1821 U+0020 | ᢌᡨ␠ | U+188C U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠮᠣ␠ | U+0020 U+182E U+1823 U+0020 | ␠ᢌᡳ␠ | U+0020 U+188C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠮᠣ᠋␠ | U+0020 U+182E U+1823 U+180B U+0020 | ␠ᢌᡭ␠ | U+0020 U+188C U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠮᠤ␠ | U+0020 U+182E U+1824 U+0020 | ␠ᢌᡳ␠ | U+0020 U+188C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠮᠤ᠋␠ | U+0020 U+182E U+1824 U+180B U+0020 | ␠ᢌᡭ␠ | U+0020 U+188C U+186D U+0020 | mapper |
| head | ␠ᠮᠥ | U+0020 U+182E U+1825 | ␠ᢌᡳ | U+0020 U+188C U+1873 | mapper |
| isolated_or_bounded | ␠ᠮᠥ␠ | U+0020 U+182E U+1825 U+0020 | ␠ᢌᡳ␠ | U+0020 U+188C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠮᠥ᠋␠ | U+0020 U+182E U+1825 U+180B U+0020 | ␠ᢌᡭᡦ␠ | U+0020 U+188C U+186D U+1866 U+0020 | mapper |
| head | ␠ᠮᠦ | U+0020 U+182E U+1826 | ␠ᢌᡳ | U+0020 U+188C U+1873 | mapper |
| isolated_or_bounded | ␠ᠮᠦ␠ | U+0020 U+182E U+1826 U+0020 | ␠ᢌᡳ␠ | U+0020 U+188C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠮᠦ᠋␠ | U+0020 U+182E U+1826 U+180B U+0020 | ␠ᢌᡭᡦ␠ | U+0020 U+188C U+186D U+1866 U+0020 | mapper |

### MVS

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠᠎ | U+0020 U+180E | ␠᠎ | U+0020 U+180E | mapper |
| isolated_or_bounded | ␠᠎␠ | U+0020 U+180E U+0020 | ␠᠎␠ | U+0020 U+180E U+0020 | mapper |
| middle | ᠎ | U+180E | ᠎ | U+180E | mapper |
| tail | ᠎␠ | U+180E U+0020 | ᠎␠ | U+180E U+0020 | mapper |
| isolated_or_bounded | ␠᠎ᠠ␠ | U+0020 U+180E U+1820 U+0020 | ␠ᡨ␠ | U+0020 U+1868 U+0020 | mapper |
| tail | ᠎ᠠ␠ | U+180E U+1820 U+0020 | ᡨ␠ | U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠᠎ᠡ␠ | U+0020 U+180E U+1821 U+0020 | ␠ᡨ␠ | U+0020 U+1868 U+0020 | mapper |
| tail | ᠎ᠡ␠ | U+180E U+1821 U+0020 | ᡨ␠ | U+1868 U+0020 | mapper |

### N

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠨ | U+0020 U+1828 | ␠ᡯ | U+0020 U+186F | mapper |
| isolated_or_bounded | ␠ᠨ␠ | U+0020 U+1828 U+0020 | ␠ᡯ␠ | U+0020 U+186F U+0020 | mapper |
| middle | ᠨ | U+1828 | ᡯ | U+186F | mapper |
| tail | ᠨ␠ | U+1828 U+0020 | ᡯ␠ | U+186F U+0020 | mapper |
| head | ␠ᠨ᠋ | U+0020 U+1828 U+180B | ␠ᡥ | U+0020 U+1865 | mapper |
| isolated_or_bounded | ␠ᠨ᠋␠ | U+0020 U+1828 U+180B U+0020 | ␠ᡥ␠ | U+0020 U+1865 U+0020 | mapper |
| middle | ᠨ᠋ | U+1828 U+180B | ᡥ | U+1865 | mapper |
| tail | ᠨ᠋␠ | U+1828 U+180B U+0020 | ᡥ␠ | U+1865 U+0020 | mapper |
| middle | ᠨ᠎ | U+1828 U+180E | ᡯ᠎ | U+186F U+180E | mapper |
| tail | ᠨ᠎␠ | U+1828 U+180E U+0020 | ᡯ᠎␠ | U+186F U+180E U+0020 | mapper |
| tail | ᠨ᠎ᠠ␠ | U+1828 U+180E U+1820 U+0020 | ᡯᡨ␠ | U+186F U+1868 U+0020 | mapper |
| tail | ᠨ᠎ᠡ␠ | U+1828 U+180E U+1821 U+0020 | ᡯᡨ␠ | U+186F U+1868 U+0020 | mapper |
| middle | ᠨᠠ | U+1828 U+1820 | ᡯᡧ | U+186F U+1867 | mapper |
| tail | ᠨᠠ␠ | U+1828 U+1820 U+0020 | ᡯᡧ␠ | U+186F U+1867 U+0020 | mapper |
| middle | ᠨᠡ | U+1828 U+1821 | ᡯᡧ | U+186F U+1867 | mapper |
| tail | ᠨᠡ␠ | U+1828 U+1821 U+0020 | ᡯᡧ␠ | U+186F U+1867 U+0020 | mapper |
| middle | ᠨᠢ | U+1828 U+1822 | ᡯᡫ | U+186F U+186B | mapper |
| tail | ᠨᠢ␠ | U+1828 U+1822 U+0020 | ᡯᡫ␠ | U+186F U+186B U+0020 | mapper |
| isolated_or_bounded | ␠ᠨᠣ␠ | U+0020 U+1828 U+1823 U+0020 | ␠ᡯᡳ␠ | U+0020 U+186F U+1873 U+0020 | mapper |
| middle | ᠨᠣ | U+1828 U+1823 | ᡯᡳ | U+186F U+1873 | mapper |
| tail | ᠨᠣ␠ | U+1828 U+1823 U+0020 | ᡯᡳ␠ | U+186F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠨᠣ᠋␠ | U+0020 U+1828 U+1823 U+180B U+0020 | ␠ᡯᡭ␠ | U+0020 U+186F U+186D U+0020 | mapper |
| tail | ᠨᠣ᠋␠ | U+1828 U+1823 U+180B U+0020 | ᡯᡭ␠ | U+186F U+186D U+0020 | mapper |
| middle | ᠨᠣ᠎ | U+1828 U+1823 U+180E | ᡯᡭ᠎ | U+186F U+186D U+180E | mapper |
| tail | ᠨᠣ᠎ᠠ␠ | U+1828 U+1823 U+180E U+1820 U+0020 | ᡯᡳᡨ␠ | U+186F U+1873 U+1868 U+0020 | mapper |
| tail | ᠨᠣ᠎ᠡ␠ | U+1828 U+1823 U+180E U+1821 U+0020 | ᡯᡳᡨ␠ | U+186F U+1873 U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠨᠤ␠ | U+0020 U+1828 U+1824 U+0020 | ␠ᡯᡳ␠ | U+0020 U+186F U+1873 U+0020 | mapper |
| middle | ᠨᠤ | U+1828 U+1824 | ᡯᡳ | U+186F U+1873 | mapper |
| tail | ᠨᠤ␠ | U+1828 U+1824 U+0020 | ᡯᡳ␠ | U+186F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠨᠤ᠋␠ | U+0020 U+1828 U+1824 U+180B U+0020 | ␠ᡯᡭ␠ | U+0020 U+186F U+186D U+0020 | mapper |
| tail | ᠨᠤ᠋␠ | U+1828 U+1824 U+180B U+0020 | ᡯᡭ␠ | U+186F U+186D U+0020 | mapper |
| middle | ᠨᠤ᠎ | U+1828 U+1824 U+180E | ᡯᡭ᠎ | U+186F U+186D U+180E | mapper |
| tail | ᠨᠤ᠎ᠠ␠ | U+1828 U+1824 U+180E U+1820 U+0020 | ᡯᡳᡨ␠ | U+186F U+1873 U+1868 U+0020 | mapper |
| tail | ᠨᠤ᠎ᠡ␠ | U+1828 U+1824 U+180E U+1821 U+0020 | ᡯᡳᡨ␠ | U+186F U+1873 U+1868 U+0020 | mapper |
| head | ␠ᠨᠥ | U+0020 U+1828 U+1825 | ␠ᡯᡳ | U+0020 U+186F U+1873 | mapper |
| isolated_or_bounded | ␠ᠨᠥ␠ | U+0020 U+1828 U+1825 U+0020 | ␠ᡯᡳ␠ | U+0020 U+186F U+1873 U+0020 | mapper |
| middle | ᠨᠥ | U+1828 U+1825 | ᡯᡳ | U+186F U+1873 | mapper |
| tail | ᠨᠥ␠ | U+1828 U+1825 U+0020 | ᡯᡳ␠ | U+186F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠨᠥ᠋␠ | U+0020 U+1828 U+1825 U+180B U+0020 | ␠ᡯᡭᡦ␠ | U+0020 U+186F U+186D U+1866 U+0020 | mapper |
| middle | ᠨᠥ᠋ | U+1828 U+1825 U+180B | ᡯᡭᡦ | U+186F U+186D U+1866 | mapper |
| tail | ᠨᠥ᠋␠ | U+1828 U+1825 U+180B U+0020 | ᡯᡭᡦ␠ | U+186F U+186D U+1866 U+0020 | mapper |
| middle | ᠨᠥ᠌ | U+1828 U+1825 U+180C | ᡯᡭᡬ᠌ | U+186F U+186D U+186C U+180C | mapper |
| head | ␠ᠨᠦ | U+0020 U+1828 U+1826 | ␠ᡯᡳ | U+0020 U+186F U+1873 | mapper |
| isolated_or_bounded | ␠ᠨᠦ␠ | U+0020 U+1828 U+1826 U+0020 | ␠ᡯᡳ␠ | U+0020 U+186F U+1873 U+0020 | mapper |
| middle | ᠨᠦ | U+1828 U+1826 | ᡯᡳ | U+186F U+1873 | mapper |
| tail | ᠨᠦ␠ | U+1828 U+1826 U+0020 | ᡯᡳ␠ | U+186F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠨᠦ᠋␠ | U+0020 U+1828 U+1826 U+180B U+0020 | ␠ᡯᡭᡦ␠ | U+0020 U+186F U+186D U+1866 U+0020 | mapper |
| middle | ᠨᠦ᠋ | U+1828 U+1826 U+180B | ᡯᡭᡦ | U+186F U+186D U+1866 | mapper |
| tail | ᠨᠦ᠋␠ | U+1828 U+1826 U+180B U+0020 | ᡯᡭᡦ␠ | U+186F U+186D U+1866 U+0020 | mapper |
| middle | ᠨᠦ᠌ | U+1828 U+1826 U+180C | ᡯᡭᡬ᠌ | U+186F U+186D U+186C U+180C | mapper |

### NG

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠩ | U+0020 U+1829 | ␠ᡪᢊ | U+0020 U+186A U+188A | mapper |
| isolated_or_bounded | ␠ᠩ␠ | U+0020 U+1829 U+0020 | ␠ᡪᢊ␠ | U+0020 U+186A U+188A U+0020 | mapper |
| middle | ᠩ | U+1829 | ᡪᢊ | U+186A U+188A | mapper |
| tail | ᠩ␠ | U+1829 U+0020 | ᡪᢊ␠ | U+186A U+188A U+0020 | mapper |

### NNBSP

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠  | U+0020 U+202F |  |  | mapper |
| isolated_or_bounded | ␠ ␠ | U+0020 U+202F U+0020 |  |  | mapper |
| middle |   | U+202F |  |  | mapper |
| tail |  ␠ | U+202F U+0020 |  |  | mapper |
| head | ␠ ᠠ | U+0020 U+202F U+1820 | ␠␠ᡨ | U+0020 U+0020 U+1868 | mapper |
| isolated_or_bounded | ␠ ᠠ␠ | U+0020 U+202F U+1820 U+0020 | ␠␠ᡨ␠ | U+0020 U+0020 U+1868 U+0020 | mapper |
| head | ␠ ᠠ᠋ | U+0020 U+202F U+1820 U+180B | ␠␠ᡥ᠋ | U+0020 U+0020 U+1865 U+180B | mapper |
| isolated_or_bounded | ␠ ᠡ␠ | U+0020 U+202F U+1821 U+0020 | ␠␠ᡨ␠ | U+0020 U+0020 U+1868 U+0020 | mapper |
| head | ␠ ᠢ | U+0020 U+202F U+1822 | ␠␠ᡫ | U+0020 U+0020 U+186B | mapper |
| isolated_or_bounded | ␠ ᠢ␠ | U+0020 U+202F U+1822 U+0020 | ␠␠ᡫ␠ | U+0020 U+0020 U+186B U+0020 | mapper |
| head | ␠ ᠢ᠋ | U+0020 U+202F U+1822 U+180B | ␠␠ᡫ | U+0020 U+0020 U+186B | mapper |
| isolated_or_bounded | ␠ ᠢ᠋␠ | U+0020 U+202F U+1822 U+180B U+0020 | ␠␠ᡫ␠ | U+0020 U+0020 U+186B U+0020 | mapper |
| isolated_or_bounded | ␠ ᠢᠢ␠ | U+0020 U+202F U+1822 U+1822 U+0020 | ␠␠ᡬᡫ␠ | U+0020 U+0020 U+186C U+186B U+0020 | mapper |
| head | ␠ ᠢᠶ | U+0020 U+202F U+1822 U+1836 | ␠␠ᡥᡬᡫ | U+0020 U+0020 U+1865 U+186C U+186B | mapper |
| head | ␠ ᠢᠶᠠ | U+0020 U+202F U+1822 U+1836 U+1820 | ␠␠ᡥᡬᢜᡧ | U+0020 U+0020 U+1865 U+186C U+189C U+1867 | mapper |
| isolated_or_bounded | ␠ ᠢᠶᠠᠨ␠ | U+0020 U+202F U+1822 U+1836 U+1820 U+1828 U+0020 | ␠␠ᡬᡬᡪᡧ␠ | U+0020 U+0020 U+186C U+186C U+186A U+1867 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠢᠶᠠᠷ␠ | U+0020 U+202F U+1822 U+1836 U+1820 U+1837 U+0020 | ␠␠ᡬᡬᡪᢝ␠ | U+0020 U+0020 U+186C U+186C U+186A U+189D U+0020 | mapper |
| head | ␠ ᠢᠶᠡ | U+0020 U+202F U+1822 U+1836 U+1821 | ␠␠ᡥᡬᢜᡧ | U+0020 U+0020 U+1865 U+186C U+189C U+1867 | mapper |
| isolated_or_bounded | ␠ ᠢᠶᠡᠨ␠ | U+0020 U+202F U+1822 U+1836 U+1821 U+1828 U+0020 | ␠␠ᡬᡬᡪᡧ␠ | U+0020 U+0020 U+186C U+186C U+186A U+1867 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠢᠶᠡᠷ␠ | U+0020 U+202F U+1822 U+1836 U+1821 U+1837 U+0020 | ␠␠ᡬᡬᡪᢝ␠ | U+0020 U+0020 U+186C U+186C U+186A U+189D U+0020 | mapper |
| head | ␠ ᠣ | U+0020 U+202F U+1823 | ␠␠ᡥᡭ | U+0020 U+0020 U+1865 U+186D | mapper |
| head | ␠ ᠣ᠋ | U+0020 U+202F U+1823 U+180B | ␠␠ᡳ | U+0020 U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ ᠣ᠋␠ | U+0020 U+202F U+1823 U+180B U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| head | ␠ ᠤ | U+0020 U+202F U+1824 | ␠␠ᡳ | U+0020 U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ ᠤ␠ | U+0020 U+202F U+1824 U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| head | ␠ ᠤ᠋ | U+0020 U+202F U+1824 U+180B | ␠␠ᡳ | U+0020 U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ ᠤ᠋␠ | U+0020 U+202F U+1824 U+180B U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠤ᠌␠ | U+0020 U+202F U+1824 U+180C U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠤᠤ␠ | U+0020 U+202F U+1824 U+1824 U+0020 | ␠␠ᡭᡳ␠ | U+0020 U+0020 U+186D U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠤᠨ␠ | U+0020 U+202F U+1824 U+1828 U+0020 | ␠␠ᡭᡧ␠ | U+0020 U+0020 U+186D U+1867 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠤᠳ␠ | U+0020 U+202F U+1824 U+1833 U+0020 | ␠␠ᡭᡭᡧ␠ | U+0020 U+0020 U+186D U+186D U+1867 U+0020 | mapper |
| head | ␠ ᠥ | U+0020 U+202F U+1825 | ␠␠ᡥᡭᡦ | U+0020 U+0020 U+1865 U+186D U+1866 | mapper |
| head | ␠ ᠥ᠋ | U+0020 U+202F U+1825 U+180B | ␠␠ᡳ | U+0020 U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ ᠥ᠋␠ | U+0020 U+202F U+1825 U+180B U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| head | ␠ ᠦ | U+0020 U+202F U+1826 | ␠␠ᡳ | U+0020 U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ ᠦ␠ | U+0020 U+202F U+1826 U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| head | ␠ ᠦ᠋ | U+0020 U+202F U+1826 U+180B | ␠␠ᡥᡳ | U+0020 U+0020 U+1865 U+1873 | mapper |
| isolated_or_bounded | ␠ ᠦ᠋␠ | U+0020 U+202F U+1826 U+180B U+0020 | ␠␠ᡥᡳ␠ | U+0020 U+0020 U+1865 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠦ᠌␠ | U+0020 U+202F U+1826 U+180C U+0020 | ␠␠ᡳ␠ | U+0020 U+0020 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠦᠦ␠ | U+0020 U+202F U+1826 U+1826 U+0020 | ␠␠ᡭᡳ␠ | U+0020 U+0020 U+186D U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠦᠨ␠ | U+0020 U+202F U+1826 U+1828 U+0020 | ␠␠ᡭᡧ␠ | U+0020 U+0020 U+186D U+1867 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠦᠳ␠ | U+0020 U+202F U+1826 U+1833 U+0020 | ␠␠ᡭᡭᡧ␠ | U+0020 U+0020 U+186D U+186D U+1867 U+0020 | mapper |
| head | ␠ ᠳ | U+0020 U+202F U+1833 | ␠␠ᢙ | U+0020 U+0020 U+1899 | mapper |
| head | ␠ ᠳ᠋ | U+0020 U+202F U+1833 U+180B | ␠␠ᢘ᠋ | U+0020 U+0020 U+1898 U+180B | mapper |
| head | ␠ ᠳᠠ | U+0020 U+202F U+1833 U+1820 | ␠␠ᢘᡧ | U+0020 U+0020 U+1898 U+1867 | mapper |
| head | ␠ ᠳᠡ | U+0020 U+202F U+1833 U+1821 | ␠␠ᢘᡧ | U+0020 U+0020 U+1898 U+1867 | mapper |
| isolated_or_bounded | ␠ ᠳᠤ␠ | U+0020 U+202F U+1833 U+1824 U+0020 | ␠␠ᢙᡳ␠ | U+0020 U+0020 U+1899 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ ᠳᠦ␠ | U+0020 U+202F U+1833 U+1826 U+0020 | ␠␠ᢙᡳ␠ | U+0020 U+0020 U+1899 U+1873 U+0020 | mapper |
| head | ␠ ᠶ | U+0020 U+202F U+1836 | ␠␠ᢜ | U+0020 U+0020 U+189C | mapper |
| head | ␠ ᠶ᠋ | U+0020 U+202F U+1836 U+180B | ␠␠ᡬ᠋ | U+0020 U+0020 U+186C U+180B | mapper |
| head | ␠ ᠶ᠋ᠢ | U+0020 U+202F U+1836 U+180B U+1822 | ␠␠ᡬᡫ | U+0020 U+0020 U+186C U+186B | mapper |
| isolated_or_bounded | ␠ ᠶ᠋ᠢ␠ | U+0020 U+202F U+1836 U+180B U+1822 U+0020 | ␠␠ᡬᡫ␠ | U+0020 U+0020 U+186C U+186B U+0020 | mapper |

### Nirugu

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠᠊ | U+0020 U+180A |  |  | mapper |
| isolated_or_bounded | ␠᠊␠ | U+0020 U+180A U+0020 |  |  | mapper |
| middle | ᠊ | U+180A |  |  | mapper |
| tail | ᠊␠ | U+180A U+0020 |  |  | mapper |

### O

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠣ | U+0020 U+1823 | ␠ᡥᡭ | U+0020 U+1865 U+186D | mapper |
| isolated_or_bounded | ␠ᠣ␠ | U+0020 U+1823 U+0020 | ␠ᡥᡭ␠ | U+0020 U+1865 U+186D U+0020 | mapper |
| middle | ᠣ | U+1823 | ᡥᡭ | U+1865 U+186D | mapper |
| tail | ᠣ␠ | U+1823 U+0020 | ᡥᡭ␠ | U+1865 U+186D U+0020 | mapper |
| head | ␠ᠣ᠋ | U+0020 U+1823 U+180B | ␠ᡳ | U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ᠣ᠋␠ | U+0020 U+1823 U+180B U+0020 | ␠ᡳ␠ | U+0020 U+1873 U+0020 | mapper |
| middle | ᠣ᠋ | U+1823 U+180B | ᡳ | U+1873 | mapper |
| tail | ᠣ᠋␠ | U+1823 U+180B U+0020 | ᡳ␠ | U+1873 U+0020 | mapper |
| tail | ᠣ᠌␠ | U+1823 U+180C U+0020 | ᡥᡭ᠌␠ | U+1865 U+186D U+180C U+0020 | mapper |
| middle | ᠣ᠎ | U+1823 U+180E | ᡥᡭ᠎ | U+1865 U+186D U+180E | mapper |
| tail | ᠣ᠎ᠠ␠ | U+1823 U+180E U+1820 U+0020 | ᡥᡭᡨ␠ | U+1865 U+186D U+1868 U+0020 | mapper |
| tail | ᠣ᠎ᠡ␠ | U+1823 U+180E U+1821 U+0020 | ᡥᡭᡨ␠ | U+1865 U+186D U+1868 U+0020 | mapper |

### OE

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠥ | U+0020 U+1825 | ␠ᡥᡭᡦ | U+0020 U+1865 U+186D U+1866 | mapper |
| isolated_or_bounded | ␠ᠥ␠ | U+0020 U+1825 U+0020 | ␠ᡥᡭᡦ␠ | U+0020 U+1865 U+186D U+1866 U+0020 | mapper |
| middle | ᠥ | U+1825 | ᡥᡭᡦ | U+1865 U+186D U+1866 | mapper |
| tail | ᠥ␠ | U+1825 U+0020 | ᡥᡭᡦ␠ | U+1865 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠥ᠋ | U+0020 U+1825 U+180B | ␠ᡳ | U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ᠥ᠋␠ | U+0020 U+1825 U+180B U+0020 | ␠ᡳ␠ | U+0020 U+1873 U+0020 | mapper |
| middle | ᠥ᠋ | U+1825 U+180B | ᡳ | U+1873 | mapper |
| tail | ᠥ᠋␠ | U+1825 U+180B U+0020 | ᡳ␠ | U+1873 U+0020 | mapper |
| middle | ᠥ᠌ | U+1825 U+180C | ᡥᡭᡬ᠌ | U+1865 U+186D U+186C U+180C | mapper |
| tail | ᠥ᠌␠ | U+1825 U+180C U+0020 | ᡥᡭᡬ᠌␠ | U+1865 U+186D U+186C U+180C U+0020 | mapper |

### P

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠫ | U+0020 U+182B | ␠ᡶ | U+0020 U+1876 | mapper |
| isolated_or_bounded | ␠ᠫ␠ | U+0020 U+182B U+0020 | ␠ᡶ␠ | U+0020 U+1876 U+0020 | mapper |
| middle | ᠫ | U+182B | ᡶ | U+1876 | mapper |
| tail | ᠫ␠ | U+182B U+0020 | ᡶ␠ | U+1876 U+0020 | mapper |
| head | ␠ᠫᠠ | U+0020 U+182B U+1820 | ␠ᡶᡪᡨ | U+0020 U+1876 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠫᠠ␠ | U+0020 U+182B U+1820 U+0020 | ␠ᡶᡪᡨ␠ | U+0020 U+1876 U+186A U+1868 U+0020 | mapper |
| middle | ᠫᠠ | U+182B U+1820 | ᡶᡪᡨ | U+1876 U+186A U+1868 | mapper |
| tail | ᠫᠠ␠ | U+182B U+1820 U+0020 | ᡶᡪᡨ␠ | U+1876 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠫᠡ | U+0020 U+182B U+1821 | ␠ᡶᡪᡨ | U+0020 U+1876 U+186A U+1868 | mapper |
| isolated_or_bounded | ␠ᠫᠡ␠ | U+0020 U+182B U+1821 U+0020 | ␠ᡶᡪᡨ␠ | U+0020 U+1876 U+186A U+1868 U+0020 | mapper |
| middle | ᠫᠡ | U+182B U+1821 | ᡶᡪᡨ | U+1876 U+186A U+1868 | mapper |
| tail | ᠫᠡ␠ | U+182B U+1821 U+0020 | ᡶᡪᡨ␠ | U+1876 U+186A U+1868 U+0020 | mapper |
| head | ␠ᠫᠢ | U+0020 U+182B U+1822 | ␠ᡶᡬᡦ | U+0020 U+1876 U+186C U+1866 | mapper |
| isolated_or_bounded | ␠ᠫᠢ␠ | U+0020 U+182B U+1822 U+0020 | ␠ᡶᡬᡦ␠ | U+0020 U+1876 U+186C U+1866 U+0020 | mapper |
| middle | ᠫᠢ | U+182B U+1822 | ᡶᡬᡦ | U+1876 U+186C U+1866 | mapper |
| tail | ᠫᠢ␠ | U+182B U+1822 U+0020 | ᡶᡬᡦ␠ | U+1876 U+186C U+1866 U+0020 | mapper |
| head | ␠ᠫᠣ | U+0020 U+182B U+1823 | ␠ᡷᡭ | U+0020 U+1877 U+186D | mapper |
| isolated_or_bounded | ␠ᠫᠣ␠ | U+0020 U+182B U+1823 U+0020 | ␠ᡷᡭ␠ | U+0020 U+1877 U+186D U+0020 | mapper |
| middle | ᠫᠣ | U+182B U+1823 | ᡷᡭ | U+1877 U+186D | mapper |
| tail | ᠫᠣ␠ | U+182B U+1823 U+0020 | ᡷᡭ␠ | U+1877 U+186D U+0020 | mapper |
| tail | ᠫᠣ᠋␠ | U+182B U+1823 U+180B U+0020 | ᡷᡭ᠋␠ | U+1877 U+186D U+180B U+0020 | mapper |
| head | ␠ᠫᠤ | U+0020 U+182B U+1824 | ␠ᡷᡭ | U+0020 U+1877 U+186D | mapper |
| isolated_or_bounded | ␠ᠫᠤ␠ | U+0020 U+182B U+1824 U+0020 | ␠ᡷᡭ␠ | U+0020 U+1877 U+186D U+0020 | mapper |
| middle | ᠫᠤ | U+182B U+1824 | ᡷᡭ | U+1877 U+186D | mapper |
| tail | ᠫᠤ␠ | U+182B U+1824 U+0020 | ᡷᡭ␠ | U+1877 U+186D U+0020 | mapper |
| tail | ᠫᠤ᠋␠ | U+182B U+1824 U+180B U+0020 | ᡷᡭ᠋␠ | U+1877 U+186D U+180B U+0020 | mapper |
| head | ␠ᠫᠥ | U+0020 U+182B U+1825 | ␠ᡷᡭ | U+0020 U+1877 U+186D | mapper |
| isolated_or_bounded | ␠ᠫᠥ␠ | U+0020 U+182B U+1825 U+0020 | ␠ᡷᡭ␠ | U+0020 U+1877 U+186D U+0020 | mapper |
| middle | ᠫᠥ | U+182B U+1825 | ᡷᡭ | U+1877 U+186D | mapper |
| tail | ᠫᠥ␠ | U+182B U+1825 U+0020 | ᡷᡭ␠ | U+1877 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠫᠥ᠋␠ | U+0020 U+182B U+1825 U+180B U+0020 | ␠ᡷᡭᡦ␠ | U+0020 U+1877 U+186D U+1866 U+0020 | mapper |
| middle | ᠫᠥ᠋ | U+182B U+1825 U+180B | ᡷᡭᡦ | U+1877 U+186D U+1866 | mapper |
| tail | ᠫᠥ᠋␠ | U+182B U+1825 U+180B U+0020 | ᡷᡭᡦ␠ | U+1877 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠫᠦ | U+0020 U+182B U+1826 | ␠ᡷᡭ | U+0020 U+1877 U+186D | mapper |
| isolated_or_bounded | ␠ᠫᠦ␠ | U+0020 U+182B U+1826 U+0020 | ␠ᡷᡭ␠ | U+0020 U+1877 U+186D U+0020 | mapper |
| middle | ᠫᠦ | U+182B U+1826 | ᡷᡭ | U+1877 U+186D | mapper |
| tail | ᠫᠦ␠ | U+182B U+1826 U+0020 | ᡷᡭ␠ | U+1877 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠫᠦ᠋␠ | U+0020 U+182B U+1826 U+180B U+0020 | ␠ᡷᡭᡦ␠ | U+0020 U+1877 U+186D U+1866 U+0020 | mapper |
| middle | ᠫᠦ᠋ | U+182B U+1826 U+180B | ᡷᡭᡦ | U+1877 U+186D U+1866 | mapper |
| tail | ᠫᠦ᠋␠ | U+182B U+1826 U+180B U+0020 | ᡷᡭᡦ␠ | U+1877 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠫᠧ | U+0020 U+182B U+1827 | ␠ᡶᢟᡦ | U+0020 U+1876 U+189F U+1866 | mapper |
| isolated_or_bounded | ␠ᠫᠧ␠ | U+0020 U+182B U+1827 U+0020 | ␠ᡶᢟᡦ␠ | U+0020 U+1876 U+189F U+1866 U+0020 | mapper |
| middle | ᠫᠧ | U+182B U+1827 | ᡶᢟᡦ | U+1876 U+189F U+1866 | mapper |
| tail | ᠫᠧ␠ | U+182B U+1827 U+0020 | ᡶᢟᡦ␠ | U+1876 U+189F U+1866 U+0020 | mapper |

### R

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠷ | U+0020 U+1837 | ␠ᢞ | U+0020 U+189E | mapper |
| isolated_or_bounded | ␠ᠷ␠ | U+0020 U+1837 U+0020 | ␠ᢞ␠ | U+0020 U+189E U+0020 | mapper |
| middle | ᠷ | U+1837 | ᢞ | U+189E | mapper |
| tail | ᠷ␠ | U+1837 U+0020 | ᢞ␠ | U+189E U+0020 | mapper |
| middle | ᠷ᠎ | U+1837 U+180E | ᢞ᠎ | U+189E U+180E | mapper |
| tail | ᠷ᠎ᠠ␠ | U+1837 U+180E U+1820 U+0020 | ᢞᡨ␠ | U+189E U+1868 U+0020 | mapper |
| tail | ᠷ᠎ᠡ␠ | U+1837 U+180E U+1821 U+0020 | ᢞᡨ␠ | U+189E U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠷᠣ␠ | U+0020 U+1837 U+1823 U+0020 | ␠ᢞᡳ␠ | U+0020 U+189E U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠷᠣ᠋␠ | U+0020 U+1837 U+1823 U+180B U+0020 | ␠ᢞᡭ␠ | U+0020 U+189E U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠷᠤ␠ | U+0020 U+1837 U+1824 U+0020 | ␠ᢞᡳ␠ | U+0020 U+189E U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠷᠤ᠋␠ | U+0020 U+1837 U+1824 U+180B U+0020 | ␠ᢞᡭ␠ | U+0020 U+189E U+186D U+0020 | mapper |
| head | ␠ᠷᠥ | U+0020 U+1837 U+1825 | ␠ᢞᡳ | U+0020 U+189E U+1873 | mapper |
| isolated_or_bounded | ␠ᠷᠥ␠ | U+0020 U+1837 U+1825 U+0020 | ␠ᢞᡳ␠ | U+0020 U+189E U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠷᠥ᠋␠ | U+0020 U+1837 U+1825 U+180B U+0020 | ␠ᢞᡭᡦ␠ | U+0020 U+189E U+186D U+1866 U+0020 | mapper |
| head | ␠ᠷᠦ | U+0020 U+1837 U+1826 | ␠ᢞᡳ | U+0020 U+189E U+1873 | mapper |
| isolated_or_bounded | ␠ᠷᠦ␠ | U+0020 U+1837 U+1826 U+0020 | ␠ᢞᡳ␠ | U+0020 U+189E U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠷᠦ᠋␠ | U+0020 U+1837 U+1826 U+180B U+0020 | ␠ᢞᡭᡦ␠ | U+0020 U+189E U+186D U+1866 U+0020 | mapper |

### RH

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠿ | U+0020 U+183F | ␠ᢪ | U+0020 U+18AA | mapper |
| isolated_or_bounded | ␠ᠿ␠ | U+0020 U+183F U+0020 | ␠ᢪ␠ | U+0020 U+18AA U+0020 | mapper |
| middle | ᠿ | U+183F | ᢪ | U+18AA | mapper |
| tail | ᠿ␠ | U+183F U+0020 | ᢪ␠ | U+18AA U+0020 | mapper |
| isolated_or_bounded | ␠ᠿᠣ␠ | U+0020 U+183F U+1823 U+0020 | ␠ᢪᡳ␠ | U+0020 U+18AA U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠿᠣ᠋␠ | U+0020 U+183F U+1823 U+180B U+0020 | ␠ᢪᡭ␠ | U+0020 U+18AA U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠿᠤ␠ | U+0020 U+183F U+1824 U+0020 | ␠ᢪᡳ␠ | U+0020 U+18AA U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠿᠤ᠋␠ | U+0020 U+183F U+1824 U+180B U+0020 | ␠ᢪᡭ␠ | U+0020 U+18AA U+186D U+0020 | mapper |
| head | ␠ᠿᠥ | U+0020 U+183F U+1825 | ␠ᢪᡳ | U+0020 U+18AA U+1873 | mapper |
| isolated_or_bounded | ␠ᠿᠥ␠ | U+0020 U+183F U+1825 U+0020 | ␠ᢪᡳ␠ | U+0020 U+18AA U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠿᠥ᠋␠ | U+0020 U+183F U+1825 U+180B U+0020 | ␠ᢪᡭᡦ␠ | U+0020 U+18AA U+186D U+1866 U+0020 | mapper |
| head | ␠ᠿᠦ | U+0020 U+183F U+1826 | ␠ᢪᡳ | U+0020 U+18AA U+1873 | mapper |
| isolated_or_bounded | ␠ᠿᠦ␠ | U+0020 U+183F U+1826 U+0020 | ␠ᢪᡳ␠ | U+0020 U+18AA U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠿᠦ᠋␠ | U+0020 U+183F U+1826 U+180B U+0020 | ␠ᢪᡭᡦ␠ | U+0020 U+18AA U+186D U+1866 U+0020 | mapper |

### S

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠰ | U+0020 U+1830 | ␠ᢔ | U+0020 U+1894 | mapper |
| isolated_or_bounded | ␠ᠰ␠ | U+0020 U+1830 U+0020 | ␠ᢔ␠ | U+0020 U+1894 U+0020 | mapper |
| middle | ᠰ | U+1830 | ᢔ | U+1894 | mapper |
| tail | ᠰ␠ | U+1830 U+0020 | ᢔ␠ | U+1894 U+0020 | mapper |
| isolated_or_bounded | ␠ᠰᠣ␠ | U+0020 U+1830 U+1823 U+0020 | ␠ᢔᡳ␠ | U+0020 U+1894 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠰᠣ᠋␠ | U+0020 U+1830 U+1823 U+180B U+0020 | ␠ᢔᡭ␠ | U+0020 U+1894 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠰᠤ␠ | U+0020 U+1830 U+1824 U+0020 | ␠ᢔᡳ␠ | U+0020 U+1894 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠰᠤ᠋␠ | U+0020 U+1830 U+1824 U+180B U+0020 | ␠ᢔᡭ␠ | U+0020 U+1894 U+186D U+0020 | mapper |
| head | ␠ᠰᠥ | U+0020 U+1830 U+1825 | ␠ᢔᡳ | U+0020 U+1894 U+1873 | mapper |
| isolated_or_bounded | ␠ᠰᠥ␠ | U+0020 U+1830 U+1825 U+0020 | ␠ᢔᡳ␠ | U+0020 U+1894 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠰᠥ᠋␠ | U+0020 U+1830 U+1825 U+180B U+0020 | ␠ᢔᡭᡦ␠ | U+0020 U+1894 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠰᠦ | U+0020 U+1830 U+1826 | ␠ᢔᡳ | U+0020 U+1894 U+1873 | mapper |
| isolated_or_bounded | ␠ᠰᠦ␠ | U+0020 U+1830 U+1826 U+0020 | ␠ᢔᡳ␠ | U+0020 U+1894 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠰᠦ᠋␠ | U+0020 U+1830 U+1826 U+180B U+0020 | ␠ᢔᡭᡦ␠ | U+0020 U+1894 U+186D U+1866 U+0020 | mapper |
| middle | ᠰᠭ | U+1830 U+182D | ᢔᢇ | U+1894 U+1887 | mapper |
| middle | ᠰᠭ᠎ | U+1830 U+182D U+180E | ᢔᡬᡨ᠎ | U+1894 U+186C U+1868 U+180E | chagh |
| middle | ᠰᠭ᠎ | U+1830 U+182D U+180E | ᢔᡬᡨ᠎ | U+1894 U+186C U+1868 U+180E | hundii |
| middle | ᠰᠭ᠎ | U+1830 U+182D U+180E | ᢔᡬᡨ᠎ | U+1894 U+186C U+1868 U+180E | saarmag |
| tail | ᠰᠭ᠎ᠠ␠ | U+1830 U+182D U+180E U+1820 U+0020 | ᢔᢉᡨ␠ | U+1894 U+1889 U+1868 U+0020 | mapper |
| middle | ᠰᠭᠠ | U+1830 U+182D U+1820 | ᢔᢉᡨ | U+1894 U+1889 U+1868 | mapper |
| tail | ᠰᠭᠠ␠ | U+1830 U+182D U+1820 U+0020 | ᢔᢉᡨ␠ | U+1894 U+1889 U+1868 U+0020 | mapper |
| middle | ᠰᠭᠡ | U+1830 U+182D U+1821 | ᢔᢊᡪᡨ | U+1894 U+188A U+186A U+1868 | mapper |
| tail | ᠰᠭᠡ␠ | U+1830 U+182D U+1821 U+0020 | ᢔᢊᡪᡨ␠ | U+1894 U+188A U+186A U+1868 U+0020 | mapper |
| middle | ᠰᠭᠢ | U+1830 U+182D U+1822 | ᢔᢊᡬᡦ | U+1894 U+188A U+186C U+1866 | mapper |
| tail | ᠰᠭᠢ␠ | U+1830 U+182D U+1822 U+0020 | ᢔᢊᡬᡦ␠ | U+1894 U+188A U+186C U+1866 U+0020 | mapper |
| middle | ᠰᠭᠣ | U+1830 U+182D U+1823 | ᢔᡱᡱᡳ | U+1894 U+1871 U+1871 U+1873 | mapper |
| tail | ᠰᠭᠣ␠ | U+1830 U+182D U+1823 U+0020 | ᢔᡱᡱᡳ␠ | U+1894 U+1871 U+1871 U+1873 U+0020 | mapper |
| tail | ᠰᠭᠣ᠋␠ | U+1830 U+182D U+1823 U+180B U+0020 | ᢔᡱᡱᡭ␠ | U+1894 U+1871 U+1871 U+186D U+0020 | mapper |
| middle | ᠰᠭᠤ | U+1830 U+182D U+1824 | ᢔᡱᡱᡳ | U+1894 U+1871 U+1871 U+1873 | mapper |
| tail | ᠰᠭᠤ␠ | U+1830 U+182D U+1824 U+0020 | ᢔᡱᡱᡳ␠ | U+1894 U+1871 U+1871 U+1873 U+0020 | mapper |
| tail | ᠰᠭᠤ᠋␠ | U+1830 U+182D U+1824 U+180B U+0020 | ᢔᡱᡱᡭ␠ | U+1894 U+1871 U+1871 U+186D U+0020 | mapper |
| middle | ᠰᠭᠥ | U+1830 U+182D U+1825 | ᢔᢋᡭ | U+1894 U+188B U+186D | mapper |
| tail | ᠰᠭᠥ␠ | U+1830 U+182D U+1825 U+0020 | ᢔᢋᡭ␠ | U+1894 U+188B U+186D U+0020 | mapper |
| middle | ᠰᠭᠥ᠌ | U+1830 U+182D U+1825 U+180C | ᢔᢋᡭ᠌ | U+1894 U+188B U+186D U+180C | mapper |
| middle | ᠰᠭᠦ | U+1830 U+182D U+1826 | ᢔᢋᡭ | U+1894 U+188B U+186D | mapper |
| tail | ᠰᠭᠦ␠ | U+1830 U+182D U+1826 U+0020 | ᢔᢋᡭ␠ | U+1894 U+188B U+186D U+0020 | mapper |
| middle | ᠰᠭᠦ᠌ | U+1830 U+182D U+1826 U+180C | ᢔᢋᡭ᠌ | U+1894 U+188B U+186D U+180C | mapper |

### SH

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠱ | U+0020 U+1831 | ␠ᢗ | U+0020 U+1897 | mapper |
| isolated_or_bounded | ␠ᠱ␠ | U+0020 U+1831 U+0020 | ␠ᢗ␠ | U+0020 U+1897 U+0020 | mapper |
| middle | ᠱ | U+1831 | ᢗ | U+1897 | mapper |
| tail | ᠱ␠ | U+1831 U+0020 | ᢗ␠ | U+1897 U+0020 | mapper |
| isolated_or_bounded | ␠ᠱᠣ␠ | U+0020 U+1831 U+1823 U+0020 | ␠ᢗᡳ␠ | U+0020 U+1897 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠱᠣ᠋␠ | U+0020 U+1831 U+1823 U+180B U+0020 | ␠ᢗᡭ␠ | U+0020 U+1897 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠱᠤ␠ | U+0020 U+1831 U+1824 U+0020 | ␠ᢗᡳ␠ | U+0020 U+1897 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠱᠤ᠋␠ | U+0020 U+1831 U+1824 U+180B U+0020 | ␠ᢗᡭ␠ | U+0020 U+1897 U+186D U+0020 | mapper |
| head | ␠ᠱᠥ | U+0020 U+1831 U+1825 | ␠ᢗᡳ | U+0020 U+1897 U+1873 | mapper |
| isolated_or_bounded | ␠ᠱᠥ␠ | U+0020 U+1831 U+1825 U+0020 | ␠ᢗᡳ␠ | U+0020 U+1897 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠱᠥ᠋␠ | U+0020 U+1831 U+1825 U+180B U+0020 | ␠ᢗᡭᡦ␠ | U+0020 U+1897 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠱᠦ | U+0020 U+1831 U+1826 | ␠ᢗᡳ | U+0020 U+1897 U+1873 | mapper |
| isolated_or_bounded | ␠ᠱᠦ␠ | U+0020 U+1831 U+1826 U+0020 | ␠ᢗᡳ␠ | U+0020 U+1897 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠱᠦ᠋␠ | U+0020 U+1831 U+1826 U+180B U+0020 | ␠ᢗᡭᡦ␠ | U+0020 U+1897 U+186D U+1866 U+0020 | mapper |

### T

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠲ | U+0020 U+1832 | ␠ᢘ | U+0020 U+1898 | mapper |
| isolated_or_bounded | ␠ᠲ␠ | U+0020 U+1832 U+0020 | ␠ᢘ␠ | U+0020 U+1898 U+0020 | mapper |
| middle | ᠲ | U+1832 | ᢘ | U+1898 | mapper |
| tail | ᠲ␠ | U+1832 U+0020 | ᢘ␠ | U+1898 U+0020 | mapper |
| middle | ᠲ᠋ | U+1832 U+180B | ᢘ᠋ | U+1898 U+180B | mapper |
| tail | ᠲ᠋␠ | U+1832 U+180B U+0020 | ᢘ᠋␠ | U+1898 U+180B U+0020 | mapper |
| isolated_or_bounded | ␠ᠲᠣ␠ | U+0020 U+1832 U+1823 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠲᠣ᠋␠ | U+0020 U+1832 U+1823 U+180B U+0020 | ␠ᢘᡭ␠ | U+0020 U+1898 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠲᠤ␠ | U+0020 U+1832 U+1824 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠲᠤ᠋␠ | U+0020 U+1832 U+1824 U+180B U+0020 | ␠ᢘᡭ␠ | U+0020 U+1898 U+186D U+0020 | mapper |
| head | ␠ᠲᠥ | U+0020 U+1832 U+1825 | ␠ᢘᡳ | U+0020 U+1898 U+1873 | mapper |
| isolated_or_bounded | ␠ᠲᠥ␠ | U+0020 U+1832 U+1825 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠲᠥ᠋␠ | U+0020 U+1832 U+1825 U+180B U+0020 | ␠ᢘᡭᡦ␠ | U+0020 U+1898 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠲᠦ | U+0020 U+1832 U+1826 | ␠ᢘᡳ | U+0020 U+1898 U+1873 | mapper |
| isolated_or_bounded | ␠ᠲᠦ␠ | U+0020 U+1832 U+1826 U+0020 | ␠ᢘᡳ␠ | U+0020 U+1898 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠲᠦ᠋␠ | U+0020 U+1832 U+1826 U+180B U+0020 | ␠ᢘᡭᡦ␠ | U+0020 U+1898 U+186D U+1866 U+0020 | mapper |

### TS

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠼ | U+0020 U+183C | ␠ᢦ | U+0020 U+18A6 | mapper |
| isolated_or_bounded | ␠ᠼ␠ | U+0020 U+183C U+0020 | ␠ᢦ␠ | U+0020 U+18A6 U+0020 | mapper |
| middle | ᠼ | U+183C | ᢦ | U+18A6 | mapper |
| tail | ᠼ␠ | U+183C U+0020 | ᢦ␠ | U+18A6 U+0020 | mapper |
| isolated_or_bounded | ␠ᠼᠣ␠ | U+0020 U+183C U+1823 U+0020 | ␠ᢦᡳ␠ | U+0020 U+18A6 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠼᠣ᠋␠ | U+0020 U+183C U+1823 U+180B U+0020 | ␠ᢦᡭ␠ | U+0020 U+18A6 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠼᠤ␠ | U+0020 U+183C U+1824 U+0020 | ␠ᢦᡳ␠ | U+0020 U+18A6 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠼᠤ᠋␠ | U+0020 U+183C U+1824 U+180B U+0020 | ␠ᢦᡭ␠ | U+0020 U+18A6 U+186D U+0020 | mapper |
| head | ␠ᠼᠥ | U+0020 U+183C U+1825 | ␠ᢦᡳ | U+0020 U+18A6 U+1873 | mapper |
| isolated_or_bounded | ␠ᠼᠥ␠ | U+0020 U+183C U+1825 U+0020 | ␠ᢦᡳ␠ | U+0020 U+18A6 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠼᠥ᠋␠ | U+0020 U+183C U+1825 U+180B U+0020 | ␠ᢦᡭᡦ␠ | U+0020 U+18A6 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠼᠦ | U+0020 U+183C U+1826 | ␠ᢦᡳ | U+0020 U+18A6 U+1873 | mapper |
| isolated_or_bounded | ␠ᠼᠦ␠ | U+0020 U+183C U+1826 U+0020 | ␠ᢦᡳ␠ | U+0020 U+18A6 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠼᠦ᠋␠ | U+0020 U+183C U+1826 U+180B U+0020 | ␠ᢦᡭᡦ␠ | U+0020 U+18A6 U+186D U+1866 U+0020 | mapper |

### U

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠤ | U+0020 U+1824 | ␠ᡥᡭ | U+0020 U+1865 U+186D | mapper |
| isolated_or_bounded | ␠ᠤ␠ | U+0020 U+1824 U+0020 | ␠ᡥᡭ␠ | U+0020 U+1865 U+186D U+0020 | mapper |
| middle | ᠤ | U+1824 | ᡥᡭ | U+1865 U+186D | mapper |
| tail | ᠤ␠ | U+1824 U+0020 | ᡥᡭ␠ | U+1865 U+186D U+0020 | mapper |
| head | ␠ᠤ᠋ | U+0020 U+1824 U+180B | ␠ᡳ | U+0020 U+1873 | mapper |
| isolated_or_bounded | ␠ᠤ᠋␠ | U+0020 U+1824 U+180B U+0020 | ␠ᡳ␠ | U+0020 U+1873 U+0020 | mapper |
| middle | ᠤ᠋ | U+1824 U+180B | ᡳ | U+1873 | mapper |
| tail | ᠤ᠋␠ | U+1824 U+180B U+0020 | ᡳ␠ | U+1873 U+0020 | mapper |
| tail | ᠤ᠌␠ | U+1824 U+180C U+0020 | ᡥᡭ᠌␠ | U+1865 U+186D U+180C U+0020 | mapper |
| middle | ᠤ᠎ | U+1824 U+180E | ᡥᡭ᠎ | U+1865 U+186D U+180E | mapper |
| tail | ᠤ᠎ᠠ␠ | U+1824 U+180E U+1820 U+0020 | ᡥᡭᡨ␠ | U+1865 U+186D U+1868 U+0020 | mapper |
| tail | ᠤ᠎ᠡ␠ | U+1824 U+180E U+1821 U+0020 | ᡥᡭᡨ␠ | U+1865 U+186D U+1868 U+0020 | mapper |

### UE

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠦ | U+0020 U+1826 | ␠ᡥᡭᡦ | U+0020 U+1865 U+186D U+1866 | mapper |
| isolated_or_bounded | ␠ᠦ␠ | U+0020 U+1826 U+0020 | ␠ᡥᡭᡦ␠ | U+0020 U+1865 U+186D U+1866 U+0020 | mapper |
| middle | ᠦ | U+1826 | ᡥᡭᡦ | U+1865 U+186D U+1866 | mapper |
| tail | ᠦ␠ | U+1826 U+0020 | ᡥᡭᡦ␠ | U+1865 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠦ᠋ | U+0020 U+1826 U+180B | ␠ᡥᡳ | U+0020 U+1865 U+1873 | mapper |
| isolated_or_bounded | ␠ᠦ᠋␠ | U+0020 U+1826 U+180B U+0020 | ␠ᡥᡳ␠ | U+0020 U+1865 U+1873 U+0020 | mapper |
| middle | ᠦ᠋ | U+1826 U+180B | ᡥᡳ | U+1865 U+1873 | mapper |
| tail | ᠦ᠋␠ | U+1826 U+180B U+0020 | ᡥᡳ␠ | U+1865 U+1873 U+0020 | mapper |
| middle | ᠦ᠌ | U+1826 U+180C | ᡥᡭᡬ᠌ | U+1865 U+186D U+186C U+180C | mapper |
| tail | ᠦ᠌␠ | U+1826 U+180C U+0020 | ᡥᡭᡬ᠌␠ | U+1865 U+186D U+186C U+180C U+0020 | mapper |

### W

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠸ | U+0020 U+1838 | ␠ᢟ | U+0020 U+189F | mapper |
| isolated_or_bounded | ␠ᠸ␠ | U+0020 U+1838 U+0020 | ␠ᢟ␠ | U+0020 U+189F U+0020 | mapper |
| middle | ᠸ | U+1838 | ᢟ | U+189F | mapper |
| tail | ᠸ␠ | U+1838 U+0020 | ᢟ␠ | U+189F U+0020 | mapper |
| middle | ᠸ᠎ | U+1838 U+180E | ᢟ᠎ | U+189F U+180E | mapper |
| tail | ᠸ᠎ᠠ␠ | U+1838 U+180E U+1820 U+0020 | ᢟᡨ␠ | U+189F U+1868 U+0020 | mapper |
| tail | ᠸ᠎ᠡ␠ | U+1838 U+180E U+1821 U+0020 | ᢟᡨ␠ | U+189F U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠸᠣ␠ | U+0020 U+1838 U+1823 U+0020 | ␠ᢟᡳ␠ | U+0020 U+189F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠸᠣ᠋␠ | U+0020 U+1838 U+1823 U+180B U+0020 | ␠ᢟᡭ␠ | U+0020 U+189F U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠸᠤ␠ | U+0020 U+1838 U+1824 U+0020 | ␠ᢟᡳ␠ | U+0020 U+189F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠸᠤ᠋␠ | U+0020 U+1838 U+1824 U+180B U+0020 | ␠ᢟᡭ␠ | U+0020 U+189F U+186D U+0020 | mapper |
| head | ␠ᠸᠥ | U+0020 U+1838 U+1825 | ␠ᢟᡳ | U+0020 U+189F U+1873 | mapper |
| isolated_or_bounded | ␠ᠸᠥ␠ | U+0020 U+1838 U+1825 U+0020 | ␠ᢟᡳ␠ | U+0020 U+189F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠸᠥ᠋␠ | U+0020 U+1838 U+1825 U+180B U+0020 | ␠ᢟᡭᡦ␠ | U+0020 U+189F U+186D U+1866 U+0020 | mapper |
| head | ␠ᠸᠦ | U+0020 U+1838 U+1826 | ␠ᢟᡳ | U+0020 U+189F U+1873 | mapper |
| isolated_or_bounded | ␠ᠸᠦ␠ | U+0020 U+1838 U+1826 U+0020 | ␠ᢟᡳ␠ | U+0020 U+189F U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠸᠦ᠋␠ | U+0020 U+1838 U+1826 U+180B U+0020 | ␠ᢟᡭᡦ␠ | U+0020 U+189F U+186D U+1866 U+0020 | mapper |

### Y

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠶ | U+0020 U+1836 | ␠ᢜ | U+0020 U+189C | mapper |
| isolated_or_bounded | ␠ᠶ␠ | U+0020 U+1836 U+0020 | ␠ᢜ␠ | U+0020 U+189C U+0020 | mapper |
| middle | ᠶ | U+1836 | ᢜ | U+189C | mapper |
| tail | ᠶ␠ | U+1836 U+0020 | ᢜ␠ | U+189C U+0020 | mapper |
| head | ␠ᠶ᠋ | U+0020 U+1836 U+180B | ␠ᢜ᠋ | U+0020 U+189C U+180B | mapper |
| middle | ᠶ᠋ | U+1836 U+180B | ᢜ᠋ | U+189C U+180B | mapper |
| middle | ᠶ᠎ | U+1836 U+180E | ᢜ᠎ | U+189C U+180E | mapper |
| tail | ᠶ᠎ᠠ␠ | U+1836 U+180E U+1820 U+0020 | ᢜᡨ␠ | U+189C U+1868 U+0020 | mapper |
| tail | ᠶ᠎ᠡ␠ | U+1836 U+180E U+1821 U+0020 | ᢜᡨ␠ | U+189C U+1868 U+0020 | mapper |
| isolated_or_bounded | ␠ᠶᠣ␠ | U+0020 U+1836 U+1823 U+0020 | ␠ᢜᡳ␠ | U+0020 U+189C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠶᠣ᠋␠ | U+0020 U+1836 U+1823 U+180B U+0020 | ␠ᢜᡭ␠ | U+0020 U+189C U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠶᠤ␠ | U+0020 U+1836 U+1824 U+0020 | ␠ᢜᡳ␠ | U+0020 U+189C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠶᠤ᠋␠ | U+0020 U+1836 U+1824 U+180B U+0020 | ␠ᢜᡭ␠ | U+0020 U+189C U+186D U+0020 | mapper |
| head | ␠ᠶᠥ | U+0020 U+1836 U+1825 | ␠ᢜᡳ | U+0020 U+189C U+1873 | mapper |
| isolated_or_bounded | ␠ᠶᠥ␠ | U+0020 U+1836 U+1825 U+0020 | ␠ᢜᡳ␠ | U+0020 U+189C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠶᠥ᠋␠ | U+0020 U+1836 U+1825 U+180B U+0020 | ␠ᢜᡭᡦ␠ | U+0020 U+189C U+186D U+1866 U+0020 | mapper |
| head | ␠ᠶᠦ | U+0020 U+1836 U+1826 | ␠ᢜᡳ | U+0020 U+189C U+1873 | mapper |
| isolated_or_bounded | ␠ᠶᠦ␠ | U+0020 U+1836 U+1826 U+0020 | ␠ᢜᡳ␠ | U+0020 U+189C U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠶᠦ᠋␠ | U+0020 U+1836 U+1826 U+180B U+0020 | ␠ᢜᡭᡦ␠ | U+0020 U+189C U+186D U+1866 U+0020 | mapper |

### Z

| Context | UTN57 | UTN57 U+ | Z52 | Z52 U+ | Mapper |
| --- | --- | --- | --- | --- | --- |
| head | ␠ᠽ | U+0020 U+183D | ␠ᢧ | U+0020 U+18A7 | mapper |
| isolated_or_bounded | ␠ᠽ␠ | U+0020 U+183D U+0020 | ␠ᢧ␠ | U+0020 U+18A7 U+0020 | mapper |
| middle | ᠽ | U+183D | ᢧ | U+18A7 | mapper |
| tail | ᠽ␠ | U+183D U+0020 | ᢧ␠ | U+18A7 U+0020 | mapper |
| isolated_or_bounded | ␠ᠽᠣ␠ | U+0020 U+183D U+1823 U+0020 | ␠ᢧᡳ␠ | U+0020 U+18A7 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠽᠣ᠋␠ | U+0020 U+183D U+1823 U+180B U+0020 | ␠ᢧᡭ␠ | U+0020 U+18A7 U+186D U+0020 | mapper |
| isolated_or_bounded | ␠ᠽᠤ␠ | U+0020 U+183D U+1824 U+0020 | ␠ᢧᡳ␠ | U+0020 U+18A7 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠽᠤ᠋␠ | U+0020 U+183D U+1824 U+180B U+0020 | ␠ᢧᡭ␠ | U+0020 U+18A7 U+186D U+0020 | mapper |
| head | ␠ᠽᠥ | U+0020 U+183D U+1825 | ␠ᢧᡳ | U+0020 U+18A7 U+1873 | mapper |
| isolated_or_bounded | ␠ᠽᠥ␠ | U+0020 U+183D U+1825 U+0020 | ␠ᢧᡳ␠ | U+0020 U+18A7 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠽᠥ᠋␠ | U+0020 U+183D U+1825 U+180B U+0020 | ␠ᢧᡭᡦ␠ | U+0020 U+18A7 U+186D U+1866 U+0020 | mapper |
| head | ␠ᠽᠦ | U+0020 U+183D U+1826 | ␠ᢧᡳ | U+0020 U+18A7 U+1873 | mapper |
| isolated_or_bounded | ␠ᠽᠦ␠ | U+0020 U+183D U+1826 U+0020 | ␠ᢧᡳ␠ | U+0020 U+18A7 U+1873 U+0020 | mapper |
| isolated_or_bounded | ␠ᠽᠦ᠋␠ | U+0020 U+183D U+1826 U+180B U+0020 | ␠ᢧᡭᡦ␠ | U+0020 U+18A7 U+186D U+1866 U+0020 | mapper |

## Reverse: Z52 to UTN57 / Delehi

### A

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡧ | U+0020 U+1867 | ␠ᠠ | U+0020 U+1820 |
| isolated_or_bounded | ␠ᡧ␠ | U+0020 U+1867 U+0020 | ␠ᠠ␠ | U+0020 U+1820 U+0020 |
| middle | ᡧ | U+1867 | ᠠ | U+1820 |
| tail | ᡧ␠ | U+1867 U+0020 | ᠠ␠ | U+1820 U+0020 |
| head | ␠ᡪ | U+0020 U+186A | ␠ᠠ | U+0020 U+1820 |
| isolated_or_bounded | ␠ᡪ␠ | U+0020 U+186A U+0020 | ␠ᠠ␠ | U+0020 U+1820 U+0020 |
| middle | ᡪ | U+186A | ᠠ | U+1820 |
| tail | ᡪ␠ | U+186A U+0020 | ᠠ␠ | U+1820 U+0020 |

### B

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡲ | U+0020 U+1872 | ␠ᠪ | U+0020 U+182A |
| isolated_or_bounded | ␠ᡲ␠ | U+0020 U+1872 U+0020 | ␠ᠪ␠ | U+0020 U+182A U+0020 |
| middle | ᡲ | U+1872 | ᠪ | U+182A |
| tail | ᡲ␠ | U+1872 U+0020 | ᠪ␠ | U+182A U+0020 |
| head | ␠ᡳᡪ | U+0020 U+1873 U+186A | ␠ᠪᠠ | U+0020 U+182A U+1820 |
| isolated_or_bounded | ␠ᡳᡪ␠ | U+0020 U+1873 U+186A U+0020 | ␠ᠪᠠ␠ | U+0020 U+182A U+1820 U+0020 |
| middle | ᡳᡪ | U+1873 U+186A | ᠪᠠ | U+182A U+1820 |
| tail | ᡳᡪ␠ | U+1873 U+186A U+0020 | ᠪᠠ␠ | U+182A U+1820 U+0020 |
| head | ␠ᡳᡬ | U+0020 U+1873 U+186C | ␠ᠪᠢ | U+0020 U+182A U+1822 |
| isolated_or_bounded | ␠ᡳᡬ␠ | U+0020 U+1873 U+186C U+0020 | ␠ᠪᠢ␠ | U+0020 U+182A U+1822 U+0020 |
| middle | ᡳᡬ | U+1873 U+186C | ᠪᠢ | U+182A U+1822 |
| tail | ᡳᡬ␠ | U+1873 U+186C U+0020 | ᠪᠢ␠ | U+182A U+1822 U+0020 |
| head | ␠ᡳᡬᡦ | U+0020 U+1873 U+186C U+1866 | ␠ᠪᠢ | U+0020 U+182A U+1822 |
| isolated_or_bounded | ␠ᡳᡬᡦ␠ | U+0020 U+1873 U+186C U+1866 U+0020 | ␠ᠪᠢ␠ | U+0020 U+182A U+1822 U+0020 |
| middle | ᡳᡬᡦ | U+1873 U+186C U+1866 | ᠪᠢ | U+182A U+1822 |
| tail | ᡳᡬᡦ␠ | U+1873 U+186C U+1866 U+0020 | ᠪᠢ␠ | U+182A U+1822 U+0020 |
| head | ␠ᡴ | U+0020 U+1874 | ␠ᠪ | U+0020 U+182A |
| isolated_or_bounded | ␠ᡴ␠ | U+0020 U+1874 U+0020 | ␠ᠪ␠ | U+0020 U+182A U+0020 |
| middle | ᡴ | U+1874 | ᠪ | U+182A |
| tail | ᡴ␠ | U+1874 U+0020 | ᠪ␠ | U+182A U+0020 |
| head | ␠ᡴᡭ | U+0020 U+1874 U+186D | ␠ᠪᠣ | U+0020 U+182A U+1823 |
| isolated_or_bounded | ␠ᡴᡭ␠ | U+0020 U+1874 U+186D U+0020 | ␠ᠪᠣ␠ | U+0020 U+182A U+1823 U+0020 |
| middle | ᡴᡭ | U+1874 U+186D | ᠪᠣ | U+182A U+1823 |
| tail | ᡴᡭ␠ | U+1874 U+186D U+0020 | ᠪᠣ␠ | U+182A U+1823 U+0020 |
| head | ␠ᡴᡭᡦ | U+0020 U+1874 U+186D U+1866 | ␠ᠪᠥ᠋ | U+0020 U+182A U+1825 U+180B |
| isolated_or_bounded | ␠ᡴᡭᡦ␠ | U+0020 U+1874 U+186D U+1866 U+0020 | ␠ᠪᠥ᠋␠ | U+0020 U+182A U+1825 U+180B U+0020 |
| middle | ᡴᡭᡦ | U+1874 U+186D U+1866 | ᠪᠥ᠋ | U+182A U+1825 U+180B |
| tail | ᡴᡭᡦ␠ | U+1874 U+186D U+1866 U+0020 | ᠪᠥ᠋␠ | U+182A U+1825 U+180B U+0020 |

### CH

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢚ | U+0020 U+189A | ␠ᠴ | U+0020 U+1834 |
| isolated_or_bounded | ␠ᢚ␠ | U+0020 U+189A U+0020 | ␠ᠴ␠ | U+0020 U+1834 U+0020 |
| middle | ᢚ | U+189A | ᠴ | U+1834 |
| tail | ᢚ␠ | U+189A U+0020 | ᠴ␠ | U+1834 U+0020 |
| head | ␠ᢚᡦ | U+0020 U+189A U+1866 | ␠ᠴ | U+0020 U+1834 |
| isolated_or_bounded | ␠ᢚᡦ␠ | U+0020 U+189A U+1866 U+0020 | ␠ᠴ␠ | U+0020 U+1834 U+0020 |
| middle | ᢚᡦ | U+189A U+1866 | ᠴ | U+1834 |
| tail | ᢚᡦ␠ | U+189A U+1866 U+0020 | ᠴ␠ | U+1834 U+0020 |

### D

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢙ | U+0020 U+1899 | ␠ᠳ᠋ | U+0020 U+1833 U+180B |
| isolated_or_bounded | ␠ᢙ␠ | U+0020 U+1899 U+0020 | ␠ᠳ᠋␠ | U+0020 U+1833 U+180B U+0020 |
| middle | ᢙ | U+1899 | ᠳ᠋ | U+1833 U+180B |
| tail | ᢙ␠ | U+1899 U+0020 | ᠳ᠋␠ | U+1833 U+180B U+0020 |
| head | ␠ᢙᡦ | U+0020 U+1899 U+1866 | ␠ᠳ᠋ | U+0020 U+1833 U+180B |
| isolated_or_bounded | ␠ᢙᡦ␠ | U+0020 U+1899 U+1866 U+0020 | ␠ᠳ᠋␠ | U+0020 U+1833 U+180B U+0020 |
| middle | ᢙᡦ | U+1899 U+1866 | ᠳ᠋ | U+1833 U+180B |
| tail | ᢙᡦ␠ | U+1899 U+1866 U+0020 | ᠳ᠋␠ | U+1833 U+180B U+0020 |

### E

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡥ | U+0020 U+1865 | ␠ᠡ | U+0020 U+1821 |
| isolated_or_bounded | ␠ᡥ␠ | U+0020 U+1865 U+0020 | ␠ᠡ␠ | U+0020 U+1821 U+0020 |
| middle | ᡥ | U+1865 | ᠡ | U+1821 |
| tail | ᡥ␠ | U+1865 U+0020 | ᠡ␠ | U+1821 U+0020 |

### Empty

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡮ | U+0020 U+186E |  |  |
| isolated_or_bounded | ␠ᡮ␠ | U+0020 U+186E U+0020 |  |  |
| middle | ᡮ | U+186E |  |  |
| tail | ᡮ␠ | U+186E U+0020 |  |  |

### F

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢠ | U+0020 U+18A0 | ␠ᠹ | U+0020 U+1839 |
| isolated_or_bounded | ␠ᢠ␠ | U+0020 U+18A0 U+0020 | ␠ᠹ␠ | U+0020 U+1839 U+0020 |
| middle | ᢠ | U+18A0 | ᠹ | U+1839 |
| tail | ᢠ␠ | U+18A0 U+0020 | ᠹ␠ | U+1839 U+0020 |
| head | ␠ᢡ | U+0020 U+18A1 | ␠ᠹ | U+0020 U+1839 |
| isolated_or_bounded | ␠ᢡ␠ | U+0020 U+18A1 U+0020 | ␠ᠹ␠ | U+0020 U+1839 U+0020 |
| middle | ᢡ | U+18A1 | ᠹ | U+1839 |
| tail | ᢡ␠ | U+18A1 U+0020 | ᠹ␠ | U+1839 U+0020 |
| head | ␠ᢡᡪ | U+0020 U+18A1 U+186A | ␠ᠹᠠ | U+0020 U+1839 U+1820 |
| isolated_or_bounded | ␠ᢡᡪ␠ | U+0020 U+18A1 U+186A U+0020 | ␠ᠹᠠ␠ | U+0020 U+1839 U+1820 U+0020 |
| middle | ᢡᡪ | U+18A1 U+186A | ᠹᠠ | U+1839 U+1820 |
| tail | ᢡᡪ␠ | U+18A1 U+186A U+0020 | ᠹᠠ␠ | U+1839 U+1820 U+0020 |
| head | ␠ᢡᡬ | U+0020 U+18A1 U+186C | ␠ᠹᠢ | U+0020 U+1839 U+1822 |
| isolated_or_bounded | ␠ᢡᡬ␠ | U+0020 U+18A1 U+186C U+0020 | ␠ᠹᠢ␠ | U+0020 U+1839 U+1822 U+0020 |
| middle | ᢡᡬ | U+18A1 U+186C | ᠹᠢ | U+1839 U+1822 |
| tail | ᢡᡬ␠ | U+18A1 U+186C U+0020 | ᠹᠢ␠ | U+1839 U+1822 U+0020 |
| head | ␠ᢡᡬᡦ | U+0020 U+18A1 U+186C U+1866 | ␠ᠹᠢ | U+0020 U+1839 U+1822 |
| isolated_or_bounded | ␠ᢡᡬᡦ␠ | U+0020 U+18A1 U+186C U+1866 U+0020 | ␠ᠹᠢ␠ | U+0020 U+1839 U+1822 U+0020 |
| middle | ᢡᡬᡦ | U+18A1 U+186C U+1866 | ᠹᠢ | U+1839 U+1822 |
| tail | ᢡᡬᡦ␠ | U+18A1 U+186C U+1866 U+0020 | ᠹᠢ␠ | U+1839 U+1822 U+0020 |
| head | ␠ᢢ | U+0020 U+18A2 | ␠ᠹ | U+0020 U+1839 |
| isolated_or_bounded | ␠ᢢ␠ | U+0020 U+18A2 U+0020 | ␠ᠹ␠ | U+0020 U+1839 U+0020 |
| middle | ᢢ | U+18A2 | ᠹ | U+1839 |
| tail | ᢢ␠ | U+18A2 U+0020 | ᠹ␠ | U+1839 U+0020 |
| head | ␠ᢢᡭ | U+0020 U+18A2 U+186D | ␠ᠹᠣ | U+0020 U+1839 U+1823 |
| isolated_or_bounded | ␠ᢢᡭ␠ | U+0020 U+18A2 U+186D U+0020 | ␠ᠹᠣ␠ | U+0020 U+1839 U+1823 U+0020 |
| middle | ᢢᡭ | U+18A2 U+186D | ᠹᠣ | U+1839 U+1823 |
| tail | ᢢᡭ␠ | U+18A2 U+186D U+0020 | ᠹᠣ␠ | U+1839 U+1823 U+0020 |
| head | ␠ᢢᡭᡦ | U+0020 U+18A2 U+186D U+1866 | ␠ᠹᠥ᠋ | U+0020 U+1839 U+1825 U+180B |
| isolated_or_bounded | ␠ᢢᡭᡦ␠ | U+0020 U+18A2 U+186D U+1866 U+0020 | ␠ᠹᠥ᠋␠ | U+0020 U+1839 U+1825 U+180B U+0020 |
| middle | ᢢᡭᡦ | U+18A2 U+186D U+1866 | ᠹᠥ᠋ | U+1839 U+1825 U+180B |
| tail | ᢢᡭᡦ␠ | U+18A2 U+186D U+1866 U+0020 | ᠹᠥ᠋␠ | U+1839 U+1825 U+180B U+0020 |

### G

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢈ | U+0020 U+1888 | ␠ᠭ | U+0020 U+182D |
| isolated_or_bounded | ␠ᢈ␠ | U+0020 U+1888 U+0020 | ␠ᠭ␠ | U+0020 U+182D U+0020 |
| middle | ᢈ | U+1888 | ᠭ | U+182D |
| tail | ᢈ␠ | U+1888 U+0020 | ᠭ␠ | U+182D U+0020 |
| head | ␠ᢉ | U+0020 U+1889 | ␠ᠭ᠎ᠠ | U+0020 U+182D U+180E U+1820 |
| isolated_or_bounded | ␠ᢉ␠ | U+0020 U+1889 U+0020 | ␠ᠭ᠎ᠠ␠ | U+0020 U+182D U+180E U+1820 U+0020 |
| middle | ᢉ | U+1889 | ᠭ᠎ᠠ | U+182D U+180E U+1820 |
| tail | ᢉ␠ | U+1889 U+0020 | ᠭ᠎ᠠ␠ | U+182D U+180E U+1820 U+0020 |
| head | ␠ᢉᡨ | U+0020 U+1889 U+1868 | ␠ᠭ᠎ᠠ | U+0020 U+182D U+180E U+1820 |
| isolated_or_bounded | ␠ᢉᡨ␠ | U+0020 U+1889 U+1868 U+0020 | ␠ᠭ᠎ᠠ␠ | U+0020 U+182D U+180E U+1820 U+0020 |
| middle | ᢉᡨ | U+1889 U+1868 | ᠭ᠎ᠠ | U+182D U+180E U+1820 |
| tail | ᢉᡨ␠ | U+1889 U+1868 U+0020 | ᠭ᠎ᠠ␠ | U+182D U+180E U+1820 U+0020 |
| head | ␠ᢊ | U+0020 U+188A | ␠ᠭ᠍ | U+0020 U+182D U+180D |
| isolated_or_bounded | ␠ᢊ␠ | U+0020 U+188A U+0020 | ␠ᠭ᠍␠ | U+0020 U+182D U+180D U+0020 |
| middle | ᢊ | U+188A | ᠭ᠍ | U+182D U+180D |
| tail | ᢊ␠ | U+188A U+0020 | ᠭ᠍␠ | U+182D U+180D U+0020 |
| head | ␠ᢋ | U+0020 U+188B | ␠ᠭ᠍ | U+0020 U+182D U+180D |
| isolated_or_bounded | ␠ᢋ␠ | U+0020 U+188B U+0020 | ␠ᠭ᠍␠ | U+0020 U+182D U+180D U+0020 |
| middle | ᢋ | U+188B | ᠭ᠍ | U+182D U+180D |
| tail | ᢋ␠ | U+188B U+0020 | ᠭ᠍␠ | U+182D U+180D U+0020 |

### H

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡸ | U+0020 U+1878 | ␠ᠬ | U+0020 U+182C |
| isolated_or_bounded | ␠ᡸ␠ | U+0020 U+1878 U+0020 | ␠ᠬ␠ | U+0020 U+182C U+0020 |
| middle | ᡸ | U+1878 | ᠬ | U+182C |
| tail | ᡸ␠ | U+1878 U+0020 | ᠬ␠ | U+182C U+0020 |
| head | ␠ᢇ | U+0020 U+1887 | ␠ᠬ᠍ | U+0020 U+182C U+180D |
| isolated_or_bounded | ␠ᢇ␠ | U+0020 U+1887 U+0020 | ␠ᠬ᠍␠ | U+0020 U+182C U+180D U+0020 |
| middle | ᢇ | U+1887 | ᠬ᠍ | U+182C U+180D |
| tail | ᢇ␠ | U+1887 U+0020 | ᠬ᠍␠ | U+182C U+180D U+0020 |
| head | ␠ᢊᡪ | U+0020 U+188A U+186A | ␠ᠬᠡ | U+0020 U+182C U+1821 |
| isolated_or_bounded | ␠ᢊᡪ␠ | U+0020 U+188A U+186A U+0020 | ␠ᠬᠡ␠ | U+0020 U+182C U+1821 U+0020 |
| middle | ᢊᡪ | U+188A U+186A | ᠬᠡ | U+182C U+1821 |
| tail | ᢊᡪ␠ | U+188A U+186A U+0020 | ᠬᠡ␠ | U+182C U+1821 U+0020 |
| head | ␠ᢊᡬ | U+0020 U+188A U+186C | ␠ᠬᠢ | U+0020 U+182C U+1822 |
| isolated_or_bounded | ␠ᢊᡬ␠ | U+0020 U+188A U+186C U+0020 | ␠ᠬᠢ␠ | U+0020 U+182C U+1822 U+0020 |
| middle | ᢊᡬ | U+188A U+186C | ᠬᠢ | U+182C U+1822 |
| tail | ᢊᡬ␠ | U+188A U+186C U+0020 | ᠬᠢ␠ | U+182C U+1822 U+0020 |
| head | ␠ᢊᡬᡦ | U+0020 U+188A U+186C U+1866 | ␠ᠬᠢ | U+0020 U+182C U+1822 |
| isolated_or_bounded | ␠ᢊᡬᡦ␠ | U+0020 U+188A U+186C U+1866 U+0020 | ␠ᠬᠢ␠ | U+0020 U+182C U+1822 U+0020 |
| middle | ᢊᡬᡦ | U+188A U+186C U+1866 | ᠬᠢ | U+182C U+1822 |
| tail | ᢊᡬᡦ␠ | U+188A U+186C U+1866 U+0020 | ᠬᠢ␠ | U+182C U+1822 U+0020 |
| head | ␠ᢋᡭ | U+0020 U+188B U+186D | ␠ᠬᠥ | U+0020 U+182C U+1825 |
| isolated_or_bounded | ␠ᢋᡭ␠ | U+0020 U+188B U+186D U+0020 | ␠ᠬᠥ␠ | U+0020 U+182C U+1825 U+0020 |
| middle | ᢋᡭ | U+188B U+186D | ᠬᠥ | U+182C U+1825 |
| tail | ᢋᡭ␠ | U+188B U+186D U+0020 | ᠬᠥ␠ | U+182C U+1825 U+0020 |
| head | ␠ᢋᡭᡦ | U+0020 U+188B U+186D U+1866 | ␠ᠬᠥ᠋ | U+0020 U+182C U+1825 U+180B |
| isolated_or_bounded | ␠ᢋᡭᡦ␠ | U+0020 U+188B U+186D U+1866 U+0020 | ␠ᠬᠥ᠋␠ | U+0020 U+182C U+1825 U+180B U+0020 |
| middle | ᢋᡭᡦ | U+188B U+186D U+1866 | ᠬᠥ᠋ | U+182C U+1825 U+180B |
| tail | ᢋᡭᡦ␠ | U+188B U+186D U+1866 U+0020 | ᠬᠥ᠋␠ | U+182C U+1825 U+180B U+0020 |
| head | ␠ᢋᡭᡬ | U+0020 U+188B U+186D U+186C | ␠ᠬᠥ | U+0020 U+182C U+1825 |
| isolated_or_bounded | ␠ᢋᡭᡬ␠ | U+0020 U+188B U+186D U+186C U+0020 | ␠ᠬᠥ␠ | U+0020 U+182C U+1825 U+0020 |
| middle | ᢋᡭᡬ | U+188B U+186D U+186C | ᠬᠥ | U+182C U+1825 |
| middle | ᢋᡭᡬ | U+188B U+186D U+186C U+E09A | ᠬᠥᠬᠥ | U+182C U+1825 U+182C U+1825 |

### HH

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢨ | U+0020 U+18A8 | ␠ᠾ | U+0020 U+183E |
| isolated_or_bounded | ␠ᢨ␠ | U+0020 U+18A8 U+0020 | ␠ᠾ␠ | U+0020 U+183E U+0020 |
| middle | ᢨ | U+18A8 | ᠾ | U+183E |
| tail | ᢨ␠ | U+18A8 U+0020 | ᠾ␠ | U+183E U+0020 |
| head | ␠ᢨᡦ | U+0020 U+18A8 U+1866 | ␠ᠾ | U+0020 U+183E |
| isolated_or_bounded | ␠ᢨᡦ␠ | U+0020 U+18A8 U+1866 U+0020 | ␠ᠾ␠ | U+0020 U+183E U+0020 |
| middle | ᢨᡦ | U+18A8 U+1866 | ᠾ | U+183E |
| tail | ᢨᡦ␠ | U+18A8 U+1866 U+0020 | ᠾ␠ | U+183E U+0020 |

### I

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡫ | U+0020 U+186B | ␠ᠢ | U+0020 U+1822 |
| isolated_or_bounded | ␠ᡫ␠ | U+0020 U+186B U+0020 | ␠ᠢ␠ | U+0020 U+1822 U+0020 |
| middle | ᡫ | U+186B | ᠢ | U+1822 |
| tail | ᡫ␠ | U+186B U+0020 | ᠢ␠ | U+1822 U+0020 |

### J

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡬ | U+0020 U+186C | ␠ᠵ | U+0020 U+1835 |
| isolated_or_bounded | ␠ᡬ␠ | U+0020 U+186C U+0020 | ␠ᠵ␠ | U+0020 U+1835 U+0020 |
| middle | ᡬ | U+186C | ᠵ | U+1835 |
| tail | ᡬ␠ | U+186C U+0020 | ᠵ␠ | U+1835 U+0020 |
| head | ␠ᢛ | U+0020 U+189B | ␠ᠵ | U+0020 U+1835 |
| isolated_or_bounded | ␠ᢛ␠ | U+0020 U+189B U+0020 | ␠ᠵ␠ | U+0020 U+1835 U+0020 |
| middle | ᢛ | U+189B | ᠵ | U+1835 |
| tail | ᢛ␠ | U+189B U+0020 | ᠵ␠ | U+1835 U+0020 |
| head | ␠ᢛᡦ | U+0020 U+189B U+1866 | ␠ᠵ | U+0020 U+1835 |
| isolated_or_bounded | ␠ᢛᡦ␠ | U+0020 U+189B U+1866 U+0020 | ␠ᠵ␠ | U+0020 U+1835 U+0020 |
| middle | ᢛᡦ | U+189B U+1866 | ᠵ | U+1835 |
| tail | ᢛᡦ␠ | U+189B U+1866 U+0020 | ᠵ␠ | U+1835 U+0020 |

### K

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢣ | U+0020 U+18A3 | ␠ᠺ | U+0020 U+183A |
| isolated_or_bounded | ␠ᢣ␠ | U+0020 U+18A3 U+0020 | ␠ᠺ␠ | U+0020 U+183A U+0020 |
| middle | ᢣ | U+18A3 | ᠺ | U+183A |
| tail | ᢣ␠ | U+18A3 U+0020 | ᠺ␠ | U+183A U+0020 |
| head | ␠ᢤ | U+0020 U+18A4 | ␠ᠺ | U+0020 U+183A |
| isolated_or_bounded | ␠ᢤ␠ | U+0020 U+18A4 U+0020 | ␠ᠺ␠ | U+0020 U+183A U+0020 |
| middle | ᢤ | U+18A4 | ᠺ | U+183A |
| tail | ᢤ␠ | U+18A4 U+0020 | ᠺ␠ | U+183A U+0020 |
| head | ␠ᢤᡪ | U+0020 U+18A4 U+186A | ␠ᠺᠠ | U+0020 U+183A U+1820 |
| isolated_or_bounded | ␠ᢤᡪ␠ | U+0020 U+18A4 U+186A U+0020 | ␠ᠺᠠ␠ | U+0020 U+183A U+1820 U+0020 |
| middle | ᢤᡪ | U+18A4 U+186A | ᠺᠠ | U+183A U+1820 |
| tail | ᢤᡪ␠ | U+18A4 U+186A U+0020 | ᠺᠠ␠ | U+183A U+1820 U+0020 |
| head | ␠ᢤᡬ | U+0020 U+18A4 U+186C | ␠ᠺᠢ | U+0020 U+183A U+1822 |
| isolated_or_bounded | ␠ᢤᡬ␠ | U+0020 U+18A4 U+186C U+0020 | ␠ᠺᠢ␠ | U+0020 U+183A U+1822 U+0020 |
| middle | ᢤᡬ | U+18A4 U+186C | ᠺᠢ | U+183A U+1822 |
| tail | ᢤᡬ␠ | U+18A4 U+186C U+0020 | ᠺᠢ␠ | U+183A U+1822 U+0020 |
| head | ␠ᢤᡬᡦ | U+0020 U+18A4 U+186C U+1866 | ␠ᠺᠢ | U+0020 U+183A U+1822 |
| isolated_or_bounded | ␠ᢤᡬᡦ␠ | U+0020 U+18A4 U+186C U+1866 U+0020 | ␠ᠺᠢ␠ | U+0020 U+183A U+1822 U+0020 |
| middle | ᢤᡬᡦ | U+18A4 U+186C U+1866 | ᠺᠢ | U+183A U+1822 |
| tail | ᢤᡬᡦ␠ | U+18A4 U+186C U+1866 U+0020 | ᠺᠢ␠ | U+183A U+1822 U+0020 |
| head | ␠ᢥ | U+0020 U+18A5 | ␠ᠺ | U+0020 U+183A |
| isolated_or_bounded | ␠ᢥ␠ | U+0020 U+18A5 U+0020 | ␠ᠺ␠ | U+0020 U+183A U+0020 |
| middle | ᢥ | U+18A5 | ᠺ | U+183A |
| tail | ᢥ␠ | U+18A5 U+0020 | ᠺ␠ | U+183A U+0020 |
| head | ␠ᢥᡭ | U+0020 U+18A5 U+186D | ␠ᠺᠣ | U+0020 U+183A U+1823 |
| isolated_or_bounded | ␠ᢥᡭ␠ | U+0020 U+18A5 U+186D U+0020 | ␠ᠺᠣ␠ | U+0020 U+183A U+1823 U+0020 |
| middle | ᢥᡭ | U+18A5 U+186D | ᠺᠣ | U+183A U+1823 |
| tail | ᢥᡭ␠ | U+18A5 U+186D U+0020 | ᠺᠣ␠ | U+183A U+1823 U+0020 |
| head | ␠ᢥᡭᡦ | U+0020 U+18A5 U+186D U+1866 | ␠ᠺᠥ᠋ | U+0020 U+183A U+1825 U+180B |
| isolated_or_bounded | ␠ᢥᡭᡦ␠ | U+0020 U+18A5 U+186D U+1866 U+0020 | ␠ᠺᠥ᠋␠ | U+0020 U+183A U+1825 U+180B U+0020 |
| middle | ᢥᡭᡦ | U+18A5 U+186D U+1866 | ᠺᠥ᠋ | U+183A U+1825 U+180B |
| tail | ᢥᡭᡦ␠ | U+18A5 U+186D U+1866 U+0020 | ᠺᠥ᠋␠ | U+183A U+1825 U+180B U+0020 |

### L

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢏ | U+0020 U+188F | ␠ᠯ | U+0020 U+182F |
| isolated_or_bounded | ␠ᢏ␠ | U+0020 U+188F U+0020 | ␠ᠯ␠ | U+0020 U+182F U+0020 |
| middle | ᢏ | U+188F | ᠯ | U+182F |
| tail | ᢏ␠ | U+188F U+0020 | ᠯ␠ | U+182F U+0020 |
| head | ␠ᢐ | U+0020 U+1890 | ␠ᠯ | U+0020 U+182F |
| isolated_or_bounded | ␠ᢐ␠ | U+0020 U+1890 U+0020 | ␠ᠯ␠ | U+0020 U+182F U+0020 |
| middle | ᢐ | U+1890 | ᠯ | U+182F |
| tail | ᢐ␠ | U+1890 U+0020 | ᠯ␠ | U+182F U+0020 |
| head | ␠ᢑ | U+0020 U+1891 | ␠ᠯ | U+0020 U+182F |
| isolated_or_bounded | ␠ᢑ␠ | U+0020 U+1891 U+0020 | ␠ᠯ␠ | U+0020 U+182F U+0020 |
| middle | ᢑ | U+1891 | ᠯ | U+182F |
| tail | ᢑ␠ | U+1891 U+0020 | ᠯ␠ | U+182F U+0020 |

### M

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢌ | U+0020 U+188C | ␠ᠮ | U+0020 U+182E |
| isolated_or_bounded | ␠ᢌ␠ | U+0020 U+188C U+0020 | ␠ᠮ␠ | U+0020 U+182E U+0020 |
| middle | ᢌ | U+188C | ᠮ | U+182E |
| tail | ᢌ␠ | U+188C U+0020 | ᠮ␠ | U+182E U+0020 |
| head | ␠ᢍ | U+0020 U+188D | ␠ᠮ | U+0020 U+182E |
| isolated_or_bounded | ␠ᢍ␠ | U+0020 U+188D U+0020 | ␠ᠮ␠ | U+0020 U+182E U+0020 |
| middle | ᢍ | U+188D | ᠮ | U+182E |
| tail | ᢍ␠ | U+188D U+0020 | ᠮ␠ | U+182E U+0020 |
| head | ␠ᢎ | U+0020 U+188E | ␠ᠮ | U+0020 U+182E |
| isolated_or_bounded | ␠ᢎ␠ | U+0020 U+188E U+0020 | ␠ᠮ␠ | U+0020 U+182E U+0020 |
| middle | ᢎ | U+188E | ᠮ | U+182E |
| tail | ᢎ␠ | U+188E U+0020 | ᠮ␠ | U+182E U+0020 |

### MVS

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡨ | U+0020 U+1868 | ␠᠎ᠠ | U+0020 U+180E U+1820 |
| isolated_or_bounded | ␠ᡨ␠ | U+0020 U+1868 U+0020 | ␠᠎ᠠ␠ | U+0020 U+180E U+1820 U+0020 |
| middle | ᡨ | U+1868 | ᠎ᠠ | U+180E U+1820 |
| tail | ᡨ␠ | U+1868 U+0020 | ᠎ᠠ␠ | U+180E U+1820 U+0020 |

### N

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡯ | U+0020 U+186F | ␠ᠨ | U+0020 U+1828 |
| isolated_or_bounded | ␠ᡯ␠ | U+0020 U+186F U+0020 | ␠ᠨ␠ | U+0020 U+1828 U+0020 |
| middle | ᡯ | U+186F | ᠨ | U+1828 |
| tail | ᡯ␠ | U+186F U+0020 | ᠨ␠ | U+1828 U+0020 |
| head | ␠ᡰ | U+0020 U+1870 | ␠ᠨ᠎ᠠ | U+0020 U+1828 U+180E U+1820 |
| isolated_or_bounded | ␠ᡰ␠ | U+0020 U+1870 U+0020 | ␠ᠨ᠎ᠠ␠ | U+0020 U+1828 U+180E U+1820 U+0020 |
| middle | ᡰ | U+1870 | ᠨ᠎ᠠ | U+1828 U+180E U+1820 |
| tail | ᡰ␠ | U+1870 U+0020 | ᠨ᠎ᠠ␠ | U+1828 U+180E U+1820 U+0020 |
| head | ␠ᡰᡨ | U+0020 U+1870 U+1868 | ␠ᠨ᠎ᠠ | U+0020 U+1828 U+180E U+1820 |
| isolated_or_bounded | ␠ᡰᡨ␠ | U+0020 U+1870 U+1868 U+0020 | ␠ᠨ᠎ᠠ␠ | U+0020 U+1828 U+180E U+1820 U+0020 |
| middle | ᡰᡨ | U+1870 U+1868 | ᠨ᠎ᠠ | U+1828 U+180E U+1820 |
| tail | ᡰᡨ␠ | U+1870 U+1868 U+0020 | ᠨ᠎ᠠ␠ | U+1828 U+180E U+1820 U+0020 |
| head | ␠ᡱ | U+0020 U+1871 | ␠ᠨ᠋ | U+0020 U+1828 U+180B |
| isolated_or_bounded | ␠ᡱ␠ | U+0020 U+1871 U+0020 | ␠ᠨ᠋␠ | U+0020 U+1828 U+180B U+0020 |
| middle | ᡱ | U+1871 | ᠨ᠋ | U+1828 U+180B |
| tail | ᡱ␠ | U+1871 U+0020 | ᠨ᠋␠ | U+1828 U+180B U+0020 |

### O

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡭ | U+0020 U+186D | ␠ᠣ᠋ | U+0020 U+1823 U+180B |
| isolated_or_bounded | ␠ᡭ␠ | U+0020 U+186D U+0020 | ␠ᠣ᠋␠ | U+0020 U+1823 U+180B U+0020 |
| middle | ᡭ | U+186D | ᠣ᠋ | U+1823 U+180B |
| tail | ᡭ␠ | U+186D U+0020 | ᠣ᠋␠ | U+1823 U+180B U+0020 |
| head | ␠ᡳ | U+0020 U+1873 | ␠ᠣ᠋ | U+0020 U+1823 U+180B |
| isolated_or_bounded | ␠ᡳ␠ | U+0020 U+1873 U+0020 | ␠ᠣ᠋␠ | U+0020 U+1823 U+180B U+0020 |
| middle | ᡳ | U+1873 | ᠣ᠋ | U+1823 U+180B |
| tail | ᡳ␠ | U+1873 U+0020 | ᠣ᠋␠ | U+1823 U+180B U+0020 |

### P

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡵ | U+0020 U+1875 | ␠ᠫ | U+0020 U+182B |
| isolated_or_bounded | ␠ᡵ␠ | U+0020 U+1875 U+0020 | ␠ᠫ␠ | U+0020 U+182B U+0020 |
| middle | ᡵ | U+1875 | ᠫ | U+182B |
| tail | ᡵ␠ | U+1875 U+0020 | ᠫ␠ | U+182B U+0020 |
| head | ␠ᡶ | U+0020 U+1876 | ␠ᠫ | U+0020 U+182B |
| isolated_or_bounded | ␠ᡶ␠ | U+0020 U+1876 U+0020 | ␠ᠫ␠ | U+0020 U+182B U+0020 |
| middle | ᡶ | U+1876 | ᠫ | U+182B |
| tail | ᡶ␠ | U+1876 U+0020 | ᠫ␠ | U+182B U+0020 |
| head | ␠ᡶᡪ | U+0020 U+1876 U+186A | ␠ᠫᠠ | U+0020 U+182B U+1820 |
| isolated_or_bounded | ␠ᡶᡪ␠ | U+0020 U+1876 U+186A U+0020 | ␠ᠫᠠ␠ | U+0020 U+182B U+1820 U+0020 |
| middle | ᡶᡪ | U+1876 U+186A | ᠫᠠ | U+182B U+1820 |
| tail | ᡶᡪ␠ | U+1876 U+186A U+0020 | ᠫᠠ␠ | U+182B U+1820 U+0020 |
| head | ␠ᡶᡬ | U+0020 U+1876 U+186C | ␠ᠫᠢ | U+0020 U+182B U+1822 |
| isolated_or_bounded | ␠ᡶᡬ␠ | U+0020 U+1876 U+186C U+0020 | ␠ᠫᠢ␠ | U+0020 U+182B U+1822 U+0020 |
| middle | ᡶᡬ | U+1876 U+186C | ᠫᠢ | U+182B U+1822 |
| tail | ᡶᡬ␠ | U+1876 U+186C U+0020 | ᠫᠢ␠ | U+182B U+1822 U+0020 |
| head | ␠ᡶᡬᡦ | U+0020 U+1876 U+186C U+1866 | ␠ᠫᠢ | U+0020 U+182B U+1822 |
| isolated_or_bounded | ␠ᡶᡬᡦ␠ | U+0020 U+1876 U+186C U+1866 U+0020 | ␠ᠫᠢ␠ | U+0020 U+182B U+1822 U+0020 |
| middle | ᡶᡬᡦ | U+1876 U+186C U+1866 | ᠫᠢ | U+182B U+1822 |
| tail | ᡶᡬᡦ␠ | U+1876 U+186C U+1866 U+0020 | ᠫᠢ␠ | U+182B U+1822 U+0020 |
| head | ␠ᡷ | U+0020 U+1877 | ␠ᠫ | U+0020 U+182B |
| isolated_or_bounded | ␠ᡷ␠ | U+0020 U+1877 U+0020 | ␠ᠫ␠ | U+0020 U+182B U+0020 |
| middle | ᡷ | U+1877 | ᠫ | U+182B |
| tail | ᡷ␠ | U+1877 U+0020 | ᠫ␠ | U+182B U+0020 |
| head | ␠ᡷᡭ | U+0020 U+1877 U+186D | ␠ᠫᠣ | U+0020 U+182B U+1823 |
| isolated_or_bounded | ␠ᡷᡭ␠ | U+0020 U+1877 U+186D U+0020 | ␠ᠫᠣ␠ | U+0020 U+182B U+1823 U+0020 |
| middle | ᡷᡭ | U+1877 U+186D | ᠫᠣ | U+182B U+1823 |
| tail | ᡷᡭ␠ | U+1877 U+186D U+0020 | ᠫᠣ␠ | U+182B U+1823 U+0020 |
| head | ␠ᡷᡭᡦ | U+0020 U+1877 U+186D U+1866 | ␠ᠫᠥ᠋ | U+0020 U+182B U+1825 U+180B |
| isolated_or_bounded | ␠ᡷᡭᡦ␠ | U+0020 U+1877 U+186D U+1866 U+0020 | ␠ᠫᠥ᠋␠ | U+0020 U+182B U+1825 U+180B U+0020 |
| middle | ᡷᡭᡦ | U+1877 U+186D U+1866 | ᠫᠥ᠋ | U+182B U+1825 U+180B |
| tail | ᡷᡭᡦ␠ | U+1877 U+186D U+1866 U+0020 | ᠫᠥ᠋␠ | U+182B U+1825 U+180B U+0020 |

### Punctuation / Other

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᡏ | U+0020 U+184F | ␠· | U+0020 U+00B7 |
| isolated_or_bounded | ␠ᡏ␠ | U+0020 U+184F U+0020 | ␠·␠ | U+0020 U+00B7 U+0020 |
| middle | ᡏ | U+184F | · | U+00B7 |
| tail | ᡏ␠ | U+184F U+0020 | ·␠ | U+00B7 U+0020 |
| head | ␠ᡐ | U+0020 U+1850 | ␠⁈ | U+0020 U+2048 |
| isolated_or_bounded | ␠ᡐ␠ | U+0020 U+1850 U+0020 | ␠⁈␠ | U+0020 U+2048 U+0020 |
| middle | ᡐ | U+1850 | ⁈ | U+2048 |
| tail | ᡐ␠ | U+1850 U+0020 | ⁈␠ | U+2048 U+0020 |
| head | ␠ᡑ | U+0020 U+1851 | ␠⁉ | U+0020 U+2049 |
| isolated_or_bounded | ␠ᡑ␠ | U+0020 U+1851 U+0020 | ␠⁉␠ | U+0020 U+2049 U+0020 |
| middle | ᡑ | U+1851 | ⁉ | U+2049 |
| tail | ᡑ␠ | U+1851 U+0020 | ⁉␠ | U+2049 U+0020 |
| head | ␠ᡒ | U+0020 U+1852 | ␠! | U+0020 U+0021 |
| isolated_or_bounded | ␠ᡒ␠ | U+0020 U+1852 U+0020 | ␠!␠ | U+0020 U+0021 U+0020 |
| middle | ᡒ | U+1852 | ! | U+0021 |
| tail | ᡒ␠ | U+1852 U+0020 | !␠ | U+0021 U+0020 |
| head | ␠ᡓ | U+0020 U+1853 | ␠? | U+0020 U+003F |
| isolated_or_bounded | ␠ᡓ␠ | U+0020 U+1853 U+0020 | ␠?␠ | U+0020 U+003F U+0020 |
| middle | ᡓ | U+1853 | ? | U+003F |
| tail | ᡓ␠ | U+1853 U+0020 | ?␠ | U+003F U+0020 |
| head | ␠ᡔ | U+0020 U+1854 | ␠; | U+0020 U+003B |
| isolated_or_bounded | ␠ᡔ␠ | U+0020 U+1854 U+0020 | ␠;␠ | U+0020 U+003B U+0020 |
| middle | ᡔ | U+1854 | ; | U+003B |
| tail | ᡔ␠ | U+1854 U+0020 | ;␠ | U+003B U+0020 |
| head | ␠ᡕ | U+0020 U+1855 | ␠( | U+0020 U+0028 |
| isolated_or_bounded | ␠ᡕ␠ | U+0020 U+1855 U+0020 | ␠(␠ | U+0020 U+0028 U+0020 |
| middle | ᡕ | U+1855 | ( | U+0028 |
| tail | ᡕ␠ | U+1855 U+0020 | (␠ | U+0028 U+0020 |
| head | ␠ᡖ | U+0020 U+1856 | ␠) | U+0020 U+0029 |
| isolated_or_bounded | ␠ᡖ␠ | U+0020 U+1856 U+0020 | ␠)␠ | U+0020 U+0029 U+0020 |
| middle | ᡖ | U+1856 | ) | U+0029 |
| tail | ᡖ␠ | U+1856 U+0020 | )␠ | U+0029 U+0020 |
| head | ␠ᡗ | U+0020 U+1857 | ␠〈 | U+0020 U+3008 |
| isolated_or_bounded | ␠ᡗ␠ | U+0020 U+1857 U+0020 | ␠〈␠ | U+0020 U+3008 U+0020 |
| middle | ᡗ | U+1857 | 〈 | U+3008 |
| tail | ᡗ␠ | U+1857 U+0020 | 〈␠ | U+3008 U+0020 |
| head | ␠ᡘ | U+0020 U+1858 | ␠〉 | U+0020 U+3009 |
| isolated_or_bounded | ␠ᡘ␠ | U+0020 U+1858 U+0020 | ␠〉␠ | U+0020 U+3009 U+0020 |
| middle | ᡘ | U+1858 | 〉 | U+3009 |
| tail | ᡘ␠ | U+1858 U+0020 | 〉␠ | U+3009 U+0020 |
| head | ␠ᡙ | U+0020 U+1859 | ␠〔 | U+0020 U+3014 |
| isolated_or_bounded | ␠ᡙ␠ | U+0020 U+1859 U+0020 | ␠〔␠ | U+0020 U+3014 U+0020 |
| middle | ᡙ | U+1859 | 〔 | U+3014 |
| tail | ᡙ␠ | U+1859 U+0020 | 〔␠ | U+3014 U+0020 |
| head | ␠ᡚ | U+0020 U+185A | ␠〕 | U+0020 U+3015 |
| isolated_or_bounded | ␠ᡚ␠ | U+0020 U+185A U+0020 | ␠〕␠ | U+0020 U+3015 U+0020 |
| middle | ᡚ | U+185A | 〕 | U+3015 |
| tail | ᡚ␠ | U+185A U+0020 | 〕␠ | U+3015 U+0020 |
| head | ␠ᡛ | U+0020 U+185B | ␠《 | U+0020 U+300A |
| isolated_or_bounded | ␠ᡛ␠ | U+0020 U+185B U+0020 | ␠《␠ | U+0020 U+300A U+0020 |
| middle | ᡛ | U+185B | 《 | U+300A |
| tail | ᡛ␠ | U+185B U+0020 | 《␠ | U+300A U+0020 |
| head | ␠ᡜ | U+0020 U+185C | ␠》 | U+0020 U+300B |
| isolated_or_bounded | ␠ᡜ␠ | U+0020 U+185C U+0020 | ␠》␠ | U+0020 U+300B U+0020 |
| middle | ᡜ | U+185C | 》 | U+300B |
| tail | ᡜ␠ | U+185C U+0020 | 》␠ | U+300B U+0020 |
| head | ␠ᡝ | U+0020 U+185D | ␠『 | U+0020 U+300E |
| isolated_or_bounded | ␠ᡝ␠ | U+0020 U+185D U+0020 | ␠『␠ | U+0020 U+300E U+0020 |
| middle | ᡝ | U+185D | 『 | U+300E |
| tail | ᡝ␠ | U+185D U+0020 | 『␠ | U+300E U+0020 |
| head | ␠ᡞ | U+0020 U+185E | ␠』 | U+0020 U+300F |
| isolated_or_bounded | ␠ᡞ␠ | U+0020 U+185E U+0020 | ␠』␠ | U+0020 U+300F U+0020 |
| middle | ᡞ | U+185E | 』 | U+300F |
| tail | ᡞ␠ | U+185E U+0020 | 』␠ | U+300F U+0020 |
| head | ␠ᡟ | U+0020 U+185F | ␠, | U+0020 U+002C |
| isolated_or_bounded | ␠ᡟ␠ | U+0020 U+185F U+0020 | ␠,␠ | U+0020 U+002C U+0020 |
| middle | ᡟ | U+185F | , | U+002C |
| tail | ᡟ␠ | U+185F U+0020 | ,␠ | U+002C U+0020 |
| head | ␠ᡠ | U+0020 U+1860 | ␠× | U+0020 U+00D7 |
| isolated_or_bounded | ␠ᡠ␠ | U+0020 U+1860 U+0020 | ␠×␠ | U+0020 U+00D7 U+0020 |
| middle | ᡠ | U+1860 | × | U+00D7 |
| tail | ᡠ␠ | U+1860 U+0020 | ×␠ | U+00D7 U+0020 |
| head | ␠ᡡ | U+0020 U+1861 | ␠※ | U+0020 U+203B |
| isolated_or_bounded | ␠ᡡ␠ | U+0020 U+1861 U+0020 | ␠※␠ | U+0020 U+203B U+0020 |
| middle | ᡡ | U+1861 | ※ | U+203B |
| tail | ᡡ␠ | U+1861 U+0020 | ※␠ | U+203B U+0020 |
| head | ␠ᡢ | U+0020 U+1862 | ␠- | U+0020 U+002D |
| isolated_or_bounded | ␠ᡢ␠ | U+0020 U+1862 U+0020 | ␠-␠ | U+0020 U+002D U+0020 |
| middle | ᡢ | U+1862 | - | U+002D |
| tail | ᡢ␠ | U+1862 U+0020 | -␠ | U+002D U+0020 |
| head | ␠ᡣ | U+0020 U+1863 | ␠\| | U+0020 U+007C |
| isolated_or_bounded | ␠ᡣ␠ | U+0020 U+1863 U+0020 | ␠\|␠ | U+0020 U+007C U+0020 |
| middle | ᡣ | U+1863 | \| | U+007C |
| tail | ᡣ␠ | U+1863 U+0020 | \|␠ | U+007C U+0020 |
| head | ␠ᡦ | U+0020 U+1866 | ␠ᡦ | U+0020 U+1866 |
| isolated_or_bounded | ␠ᡦ␠ | U+0020 U+1866 U+0020 | ␠ᡦ␠ | U+0020 U+1866 U+0020 |
| middle | ᡦ | U+1866 | ᡦ | U+1866 |
| tail | ᡦ␠ | U+1866 U+0020 | ᡦ␠ | U+1866 U+0020 |

### R

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢝ | U+0020 U+189D | ␠ᠷ | U+0020 U+1837 |
| isolated_or_bounded | ␠ᢝ␠ | U+0020 U+189D U+0020 | ␠ᠷ␠ | U+0020 U+1837 U+0020 |
| middle | ᢝ | U+189D | ᠷ | U+1837 |
| tail | ᢝ␠ | U+189D U+0020 | ᠷ␠ | U+1837 U+0020 |
| head | ␠ᢞ | U+0020 U+189E | ␠ᠷ | U+0020 U+1837 |
| isolated_or_bounded | ␠ᢞ␠ | U+0020 U+189E U+0020 | ␠ᠷ␠ | U+0020 U+1837 U+0020 |
| middle | ᢞ | U+189E | ᠷ | U+1837 |
| tail | ᢞ␠ | U+189E U+0020 | ᠷ␠ | U+1837 U+0020 |

### RH

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢪ | U+0020 U+18AA | ␠ᠿ | U+0020 U+183F |
| isolated_or_bounded | ␠ᢪ␠ | U+0020 U+18AA U+0020 | ␠ᠿ␠ | U+0020 U+183F U+0020 |
| middle | ᢪ | U+18AA | ᠿ | U+183F |
| tail | ᢪ␠ | U+18AA U+0020 | ᠿ␠ | U+183F U+0020 |
| head | ␠ᢪᡦ | U+0020 U+18AA U+1866 | ␠ᠿ | U+0020 U+183F |
| isolated_or_bounded | ␠ᢪᡦ␠ | U+0020 U+18AA U+1866 U+0020 | ␠ᠿ␠ | U+0020 U+183F U+0020 |
| middle | ᢪᡦ | U+18AA U+1866 | ᠿ | U+183F |
| tail | ᢪᡦ␠ | U+18AA U+1866 U+0020 | ᠿ␠ | U+183F U+0020 |

### S

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢓ | U+0020 U+1893 | ␠ᠰ | U+0020 U+1830 |
| isolated_or_bounded | ␠ᢓ␠ | U+0020 U+1893 U+0020 | ␠ᠰ␠ | U+0020 U+1830 U+0020 |
| middle | ᢓ | U+1893 | ᠰ | U+1830 |
| tail | ᢓ␠ | U+1893 U+0020 | ᠰ␠ | U+1830 U+0020 |
| head | ␠ᢔ | U+0020 U+1894 | ␠ᠰ | U+0020 U+1830 |
| isolated_or_bounded | ␠ᢔ␠ | U+0020 U+1894 U+0020 | ␠ᠰ␠ | U+0020 U+1830 U+0020 |
| middle | ᢔ | U+1894 | ᠰ | U+1830 |
| tail | ᢔ␠ | U+1894 U+0020 | ᠰ␠ | U+1830 U+0020 |

### SH

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢖ | U+0020 U+1896 | ␠ᠱ | U+0020 U+1831 |
| isolated_or_bounded | ␠ᢖ␠ | U+0020 U+1896 U+0020 | ␠ᠱ␠ | U+0020 U+1831 U+0020 |
| middle | ᢖ | U+1896 | ᠱ | U+1831 |
| tail | ᢖ␠ | U+1896 U+0020 | ᠱ␠ | U+1831 U+0020 |
| head | ␠ᢗ | U+0020 U+1897 | ␠ᠱ | U+0020 U+1831 |
| isolated_or_bounded | ␠ᢗ␠ | U+0020 U+1897 U+0020 | ␠ᠱ␠ | U+0020 U+1831 U+0020 |
| middle | ᢗ | U+1897 | ᠱ | U+1831 |
| tail | ᢗ␠ | U+1897 U+0020 | ᠱ␠ | U+1831 U+0020 |

### T

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢘ | U+0020 U+1898 | ␠ᠲ | U+0020 U+1832 |
| isolated_or_bounded | ␠ᢘ␠ | U+0020 U+1898 U+0020 | ␠ᠲ␠ | U+0020 U+1832 U+0020 |
| middle | ᢘ | U+1898 | ᠲ | U+1832 |
| tail | ᢘ␠ | U+1898 U+0020 | ᠲ␠ | U+1832 U+0020 |
| head | ␠ᢘᡦ | U+0020 U+1898 U+1866 | ␠ᠲ | U+0020 U+1832 |
| isolated_or_bounded | ␠ᢘᡦ␠ | U+0020 U+1898 U+1866 U+0020 | ␠ᠲ␠ | U+0020 U+1832 U+0020 |
| middle | ᢘᡦ | U+1898 U+1866 | ᠲ | U+1832 |
| tail | ᢘᡦ␠ | U+1898 U+1866 U+0020 | ᠲ␠ | U+1832 U+0020 |

### TS

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢦ | U+0020 U+18A6 | ␠ᠼ | U+0020 U+183C |
| isolated_or_bounded | ␠ᢦ␠ | U+0020 U+18A6 U+0020 | ␠ᠼ␠ | U+0020 U+183C U+0020 |
| middle | ᢦ | U+18A6 | ᠼ | U+183C |
| tail | ᢦ␠ | U+18A6 U+0020 | ᠼ␠ | U+183C U+0020 |
| head | ␠ᢦᡦ | U+0020 U+18A6 U+1866 | ␠ᠼ | U+0020 U+183C |
| isolated_or_bounded | ␠ᢦᡦ␠ | U+0020 U+18A6 U+1866 U+0020 | ␠ᠼ␠ | U+0020 U+183C U+0020 |
| middle | ᢦᡦ | U+18A6 U+1866 | ᠼ | U+183C |
| tail | ᢦᡦ␠ | U+18A6 U+1866 U+0020 | ᠼ␠ | U+183C U+0020 |

### W

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢟ | U+0020 U+189F | ␠ᠸ | U+0020 U+1838 |
| isolated_or_bounded | ␠ᢟ␠ | U+0020 U+189F U+0020 | ␠ᠸ␠ | U+0020 U+1838 U+0020 |
| middle | ᢟ | U+189F | ᠸ | U+1838 |
| tail | ᢟ␠ | U+189F U+0020 | ᠸ␠ | U+1838 U+0020 |
| head | ␠ᢟᡦ | U+0020 U+189F U+1866 | ␠ᠸ | U+0020 U+1838 |
| isolated_or_bounded | ␠ᢟᡦ␠ | U+0020 U+189F U+1866 U+0020 | ␠ᠸ␠ | U+0020 U+1838 U+0020 |
| middle | ᢟᡦ | U+189F U+1866 | ᠸ | U+1838 |
| tail | ᢟᡦ␠ | U+189F U+1866 U+0020 | ᠸ␠ | U+1838 U+0020 |

### Y

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢜ | U+0020 U+189C | ␠ᠶ | U+0020 U+1836 |
| isolated_or_bounded | ␠ᢜ␠ | U+0020 U+189C U+0020 | ␠ᠶ␠ | U+0020 U+1836 U+0020 |
| middle | ᢜ | U+189C | ᠶ | U+1836 |
| tail | ᢜ␠ | U+189C U+0020 | ᠶ␠ | U+1836 U+0020 |

### Z

| Context | Z52 | Z52 U+ | UTN57 | UTN57 U+ |
| --- | --- | --- | --- | --- |
| head | ␠ᢧ | U+0020 U+18A7 | ␠ᠽ | U+0020 U+183D |
| isolated_or_bounded | ␠ᢧ␠ | U+0020 U+18A7 U+0020 | ␠ᠽ␠ | U+0020 U+183D U+0020 |
| middle | ᢧ | U+18A7 | ᠽ | U+183D |
| tail | ᢧ␠ | U+18A7 U+0020 | ᠽ␠ | U+183D U+0020 |
| head | ␠ᢧᡦ | U+0020 U+18A7 U+1866 | ␠ᠽ | U+0020 U+183D |
| isolated_or_bounded | ␠ᢧᡦ␠ | U+0020 U+18A7 U+1866 U+0020 | ␠ᠽ␠ | U+0020 U+183D U+0020 |
| middle | ᢧᡦ | U+18A7 U+1866 | ᠽ | U+183D |
| tail | ᢧᡦ␠ | U+18A7 U+1866 U+0020 | ᠽ␠ | U+183D U+0020 |
