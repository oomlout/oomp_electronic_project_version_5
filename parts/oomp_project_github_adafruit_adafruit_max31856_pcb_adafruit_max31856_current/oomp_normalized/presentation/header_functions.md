# Adafruit MAX31856 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Thermocouple SPI and status

SCK, SDI and CS reach U2 via D2, D3 and D1. U2 SDI uses the SDO_3V net. SDO, DRDY and FAULT are direct. VIN, 3.3V and GND are present.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C4.1, C5.1, C7.1, R3.2, R4.2, R5.2, U1.5 (OUT), U2.5 (AVDD), U2.8 (DVDD) |
| 1 | DRDY | U2.7 (~{DRDY}) |
| 7 | GND | C1.1, C3.2, C4.2, C5.2, C6.2, C7.2, U1.2 (GND), U2.1 (AGND), U2.14 (DGND) |
| 6 | SCK | D2.C |
| 4 | SDI | D3.C |
| 5 | SDO | U2.11 (SDO) |
| 9 | VIN | C6.1, U1.1 (IN), U1.3 (EN) |
| 3 | ~{CS} | D1.C |
| 2 | ~{FAULT} | U2.13 (~{FAULT}) |
