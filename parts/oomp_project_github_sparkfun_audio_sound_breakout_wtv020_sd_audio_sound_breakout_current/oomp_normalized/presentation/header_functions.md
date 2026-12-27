# Audio Sound Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Playback controls

PREV, PLAY, NEXT, BUSY, DIN and DCLK reach IC1. VCC supplies U2. The card bus is separate.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | BUSY | IC1.4 (P06) |
| 3 | DCLK | IC1.2 (P04) |
| 4 | DIN | IC1.3 (P05) |
| 7 | NEXT | IC1.20 (P02) |
| 6 | PLAY | IC1.5 (P07) |
| 1 | PREV | IC1.1 (P03) |
| 2 | VCC | JP3.2 (1), U2.1 (IN), U2.3 (EN) |

## JP2 · Speaker and PWM

SPK- and SPK+ reach IC1.8 and .7, PWM reaches PAD_EQO. RESET reaches C2 and Q1. NC is isolated.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C1.1, IC1.14 (VDD), IC1.6 (VCC), Q1.3 (C), R1.2, U1.4 (VCC), U2.5 (OUT) |
| 6 | GND | C1.2, C2.1, IC1.12 (GND), JP3.1 (2), Q1.1 (B), U1.6 (GND), U1.CD1 (SHIELD), U1.CD2 (SHIELD), U1.GND1 (SHIELD), U1.GND3 (SHIELD), U2.2 (GND) |
| 2 | NC | — |
| 1 | PWM | C3.2, IC1.10 (PAD_EQO), R2.1 |
| 5 | RESET | C2.2, IC1.17 (RESET), Q1.2 (E) |
| 4 | SPK+ | IC1.7 (SPK_P) |
| 3 | SPK- | IC1.8 (SPK_N) |
