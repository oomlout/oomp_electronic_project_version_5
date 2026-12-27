# Adafruit MAX31865 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · RTD SPI and data ready

SDI_5V, SCLK_5V and CS_5V reach U1 via D1, D2 and D3. SDO and DRDY connect directly. VIN, VDD and GND are present.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CS_5V | D3.C |
| 8 | DRDY | U1.18 (DRDY) |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, SJ1.1, U1.10 (AGND), U1.15 (GND), U1.16 (ANGD), U1.PAD, U3.2 (GND) |
| 4 | SCLK_5V | D2.C |
| 6 | SDI_5V | D1.C |
| 5 | SDO | U1.14 (SDO) |
| 3 | VDD | C1.1, C5.1, FB1.2 (P$2), R6.2, R7.2, R8.2, U1.19 (DVDD), U3.5 (OUT) |
| 1 | VIN | C4.1, U3.1 (IN), U3.3 (EN) |
