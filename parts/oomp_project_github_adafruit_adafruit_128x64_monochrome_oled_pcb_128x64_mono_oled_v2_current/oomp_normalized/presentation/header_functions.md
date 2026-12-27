# 128x64 Mono OLED PCB v2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Selectable OLED bus

SJ1 and SJ2 affect mode. Data and clock pass MOSFETs. DC/SA0, reset and CS use separate diodes.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C2.1 (P$1), C6.2 (P$2), C7.2 (P$2), Q1.1 (G), Q2.1 (G), R4.2, R5.2, R6.2, R11.2, R12.2, SJ2.1, U1.6 (VBAT) and 2 more in the pin evidence |
| 5 | CS_5.0V | D1.C |
| 2 | D0/SCLK/SCK_5.0V | Q2.3 (D), R14.1 |
| 1 | D1/MOSI/SDA_5.0V | Q1.3 (D), R13.1 |
| 3 | DC/SA0_5.0V | D3.C |
| 8 | GND | C1.2 (P$2), C2.2 (P$2), C5.1 (P$1), C6.1 (P$1), C7.1 (P$1), C8.1 (P$1), R2.1, R3.1, U1.1 (NC(GND)), U1.10 (BS0), U1.12 (BS2), U1.29 (VLSS) and 3 more in the pin evidence |
| 4 | RST_5.0V | D2.C |
| 7 | VIN | C1.1 (P$1), R13.2, R14.2, U2.1 (IN), U2.3 (EN) |
