# Adafruit UDA1334 I2 S DAC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · DAC control and clock

SYSCLK_IN, SFOR1, MUTE, SFOR0, PLL_IN and DEEM/CLKOUT all pull low via 10k.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | DEEM/CLKOUT | R8.2, U1.9 (DEEM/CLKOUT) |
| 3 | MUTE | R9.2, U1.8 (MUTE) |
| 5 | PLL_IN | R1.2, U1.10 (PLL0) |
| 4 | SFOR0 | R10.2, U1.11 (SFOR0) |
| 2 | SFOR1 | R2.2, U1.7 (SFOR1) |
| 1 | SYSCLK_IN | R7.2, U1.6 (SYSCLK/PLL1) |

## JP3 · I²S and stereo out

WORDSEL_IN, DATA_IN and BITCLK_IN feed U1. OUTL/R couple via C6/C10. GND and AGND meet via FB2.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C12.1, FB1.2 (P$2), U1.4 (VDDD), U2.5 (OUT) |
| 8 | AGND | C1.2, C2.2, C5.2, C7.2, C8.2, C9.2, FB2.1 (P$1), R3.1, R5.1, U1.15 (VSSA), X2.1 (P$1) |
| 6 | BITCLK_IN | U1.1 (BCK) |
| 5 | DATA_IN | U1.3 (DATAI) |
| 3 | GND | C3.2, C4.2, C11.2, C12.2, FB2.2 (P$2), R1.1, R2.1, R7.1, R8.1, R9.1, R10.1, U1.5 (VSSD) and 1 more in the pin evidence |
| 7 | OUTL | C7.1, R4.2, X2.2 (P$5), X2.4 (P$4) |
| 9 | OUTR | C8.1, R6.2, X2.3 (P$2), X2.5 (P$3) |
| 1 | VIN | C11.1, U2.1 (IN), U2.3 (EN) |
| 4 | WORDSEL_IN | U1.2 (WS) |
