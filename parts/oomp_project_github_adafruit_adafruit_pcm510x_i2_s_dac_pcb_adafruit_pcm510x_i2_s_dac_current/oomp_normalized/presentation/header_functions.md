# Adafruit PCM510x I2 S DAC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · DAC format and clock

FORMAT, FILTER, DEMPH and SCK_IN pull to AGND. MUTE pulls to 3.3V. All reach X1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C12.1, C15.1, C16.1, FB1.2 (P$2), R9.1, U2.5 (OUT), X1.20 (DVDD) |
| 6 | DEMPH | R8.2, X1.10 (DEMP) |
| 5 | FILTER | R2.2, X1.11 (FLT) |
| 2 | FORMAT | R10.2, X1.16 (FMT) |
| 3 | MUTE | R9.2, X1.17 (XSMT) |
| 4 | SCK_IN | R1.2, X1.12 (SCK) |

## JP2 · I²S and stereo out

WORDSEL_IN, DATA_IN and BITCLK_IN feed the DAC. OUTL/R share X3 after RC filtering. VIN and AGND.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AGND | C7.2, C8.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.2, C18.2, C19.2, C20.2, C21.2 and 10 more in the pin evidence |
| 7 | AGND | C7.2, C8.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.2, C18.2, C19.2, C20.2, C21.2 and 10 more in the pin evidence |
| 5 | BITCLK_IN | X1.13 (BCLK) |
| 4 | DATA_IN | X1.14 (DIN) |
| 6 | OUTL | C7.1, R4.2, X3.4 (TIP), X3.6 (TIP_SW) |
| 8 | OUTR | C8.1, R6.2, X3.3 (RING2), X3.5 (R2_SW) |
| 1 | VIN | C11.1, U2.1 (IN), U2.3 (EN) |
| 3 | WORDSEL_IN | X1.15 (LRCK) |
