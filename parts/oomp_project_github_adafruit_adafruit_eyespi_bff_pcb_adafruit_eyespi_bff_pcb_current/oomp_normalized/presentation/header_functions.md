# Adafruit EYESPI BFF PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP10 · RESET access

RESET reaches X1. Only peer is X1 reset.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RESET} | X1.8 (RESET) |

## JP2 · INT access

INT reaches X1. Optional link via SJ6 to A0.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | SJ6.2, X1.15 (INT) |

## JP4 · TS_CS access

TS_CS reaches X1. Optional link via SJ5 to A1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | TS_CS | SJ5.2, X1.12 (TS_CS) |

## JP5 · MEM_CS access

MEM_CS reaches X1. Optional link via SJ4 to A2.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MEM_CS | SJ4.2, X1.11 (MEM_CS) |

## JP6 · SD_CS access

SD_CS reaches X1. Optional link via SJ3 to A3.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SD_CS | SJ3.2, X1.10 (SD_CS) |

## JP7 · TFT_CS access

TFT_CS reaches X1. Optional link via SJ2 to TX.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | TFT_CS | SJ2.2, X1.9 (DISP_CS) |

## JP8 · TFT_DC access

TFT_DC reaches X1. Optional link via SJ1 to RX.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | TFT_DC | SJ1.2, X1.7 (DC) |

## JP9 · LITE access

LITE reaches X1. Only peer is X1 BACKLITE.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LITE | X1.2 (BACKLITE) |
