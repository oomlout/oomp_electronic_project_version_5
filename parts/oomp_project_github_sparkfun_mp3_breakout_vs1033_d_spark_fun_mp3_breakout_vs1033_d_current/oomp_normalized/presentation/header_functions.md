# Spark Fun MP3 Breakout VS1033 D · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm the fitted codec and pinout. Project VS1033D, U2 value VS1053, symbol VS1033.

## JP3 · Line input and I/O

LINEIN feeds R13. VCO and GPIO4 to GPIO7 reach U2. AGND can link to GND via JP4.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | AGND | C1.C (-), C2.2, C9.1, C10.2, C11.2, C12.2, C17.2, C18.2, C19.2, C23.2, C24.2, JP4.2 and 5 more in the pin evidence |
| 6 | GPIO4 | R14.2, U2.36 (GPIO4/I2S_LROUT) |
| 5 | GPIO5 | R15.2, U2.25 (GPIO5/I2C_MCLK) |
| 2 | GPIO6 | R17.2, U2.11 (GPIO6) |
| 3 | GPIO7 | R16.2, U2.12 (GPIO7) |
| 1 | LINEIN | C23.1, R13.2 |
| 4 | VCO | U2.15 (VCO) |

## JP1 · Codec control

U2 RX, TX, DREQ, BSYNC, RESET and GPIO2/3. MICN is direct and MICP feeds R12.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | BSYNC | U2.13 (XDCS/BSYNC) |
| 7 | DREQ | U2.8 (DREQ) |
| 1 | GND | C3.1, C4.C (-), C5.2, C6.C (-), C7.2, C8.1, C13.2, C14.2, C15.2, C16.2, C20.2, C21.2 and 19 more in the pin evidence |
| 6 | GPIO2 | R11.2, U2.9 (GPIO2/DCLK) |
| 5 | GPIO3 | R10.2, U2.10 (GPIO3/SDATA) |
| 9 | MICN | U2.2 (MICN) |
| 10 | MICP | C24.1, R12.2 |
| 8 | RESET | R5.1, U2.3 (XRESET) |
| 2 | RX | R2.1, U2.26 (RX) |
| 3 | TX | U2.27 (TX) |

## JP2 · SPI and outputs

CS, SCLK, SI and SO reach U2. LEFT, RIGHT and GBUF also feed RC branches. GPIO0 and GPIO1 have pulls to GND.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | CS | U2.23 (XCS) |
| 3 | GBUF | R7.2, U2.42 (GBUF) |
| 6 | GPIO0 | R4.2, U2.33 (GPIO0/I2S_SCLK) |
| 5 | GPIO1 | R3.2, U2.34 (GPIO1/I2S_SDATA) |
| 4 | LEFT | R9.2, U2.46 (LEFT) |
| 2 | RIGHT | R6.2, U2.39 (RIGHT) |
| 9 | SCLK | U2.28 (SCLK) |
| 8 | SI | U2.29 (SI) |
| 7 | SO | U2.30 (S0) |
| 1 | VCC | R8.2, U$2.1 (IN), U$2.3 (EN), U$12.1 (IN), U$12.3 (EN), U1.1 (IN), U1.3 (EN) |
