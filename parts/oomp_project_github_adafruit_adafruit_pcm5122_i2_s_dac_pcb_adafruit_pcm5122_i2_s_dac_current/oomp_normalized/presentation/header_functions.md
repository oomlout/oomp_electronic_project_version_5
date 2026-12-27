# Adafruit PCM5122 I2 S DAC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · DAC control and mode

DEMPH reaches VCOM. SCL/SCK, SDA/MOSI, MODE2/CS and ADDR1/MISO/FMT share functions. Mode unknown.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADDR1/MISO/FMT | R1.6 (2), U1.24 (ADR1) |
| 2 | ADDR2/SDOUT | R15.7 (2), U1.16 (ADR2) |
| 3 | AGAIN | R15.8 (2), U1.15 (GPIO3) |
| 8 | ATT0 | R3.6 (2), U1.13 (GPIO5) |
| 10 | DEMPH | C3.1, R8.2, U1.10 (VCOM) |
| 9 | FILTER | R1.8 (2), U1.19 (GPIO6) |
| 4 | MODE1 | R15.6 (2), U1.17 (MODE1) |
| 5 | MODE2/CS | R15.5 (2), U1.18 (MODE2) |
| 7 | SCL/SCK | R3.7 (2), U1.12 (SCL) |
| 6 | SDA/MOSI | R3.8 (2), U1.11 (SDA) |

## JP3 · I²S and stereo out

WORDSEL_IN, DATA_IN and BITCLK_IN feed the DAC. OUTL/R share X3 after RC filtering. MCLK and MUTE direct.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AGND | C1.2, C3.2, C7.2, C8.2, C11.2, C12.2, C13.2, C14.2, C16.2, C19.2, C21.2, C22.2 and 15 more in the pin evidence |
| 9 | AGND | C1.2, C3.2, C7.2, C8.2, C11.2, C12.2, C13.2, C14.2, C16.2, C19.2, C21.2, C22.2 and 15 more in the pin evidence |
| 5 | BITCLK_IN | U1.21 (BCK) |
| 4 | DATA_IN | U1.22 (DIN) |
| 6 | MCLK | R1.7 (2), U1.20 (SCK) |
| 7 | MUTE | R1.5 (2), U1.25 (XSMT) |
| 8 | OUTL | C7.1, R4.2, X3.4 (TIP), X3.6 (TIP_SW) |
| 10 | OUTR | C8.1, R6.2, X3.3 (RING2), X3.5 (R2_SW) |
| 1 | VIN | C11.1, U2.1 (IN), U2.3 (EN) |
| 3 | WORDSEL_IN | U1.23 (LRCK) |
