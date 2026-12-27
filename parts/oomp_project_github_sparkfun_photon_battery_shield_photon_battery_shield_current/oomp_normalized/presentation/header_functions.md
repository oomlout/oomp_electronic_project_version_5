# Photon Battery Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Photon battery interface

SCL and SDA serve the battery monitor alongside D6, VIN, 3.3 V and ground.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/host/photon`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 24 | 3.3V | C2.1, SJ2.2, U1.3 (VDD) |
| 3V3 | 3.3V | C2.1, SJ2.2, U1.3 (VDD) |
| 19 | D6 | SJ1.1 |
| D6 | D6 | SJ1.1 |
| 2 | GND | C1.2, C2.2, C3.2, JP1.GND (GNDBREAK), JP1.P$4 (GND), JP2.1 (2), R1.1, R3.2, U1.1 (CTG), U1.4 (GND), U1.EP (GND), U2.2 (VSS) |
| 21 | GND | C1.2, C2.2, C3.2, JP1.GND (GNDBREAK), JP1.P$4 (GND), JP2.1 (2), R1.1, R3.2, U1.1 (CTG), U1.4 (GND), U1.EP (GND), U2.2 (VSS) |
| GND@0 | GND | C1.2, C2.2, C3.2, JP1.GND (GNDBREAK), JP1.P$4 (GND), JP2.1 (2), R1.1, R3.2, U1.1 (CTG), U1.4 (GND), U1.EP (GND), U2.2 (VSS) |
| GND@2 | GND | C1.2, C2.2, C3.2, JP1.GND (GNDBREAK), JP1.P$4 (GND), JP2.1 (2), R1.1, R3.2, U1.1 (CTG), U1.4 (GND), U1.EP (GND), U2.2 (VSS) |
| 18 | — | — |
| D5 | — | — |
| 17 | — | — |
| D4 | — | — |
| 20 | — | — |
| D7 | — | — |
| 16 | — | — |
| D3 | — | — |
| 12 | — | — |
| A0 | — | — |
| 11 | — | — |
| A1 | — | — |
| 10 | — | — |
| A2 | — | — |
| 9 | — | — |
| A3 | — | — |
| 8 | — | — |
| A4 | — | — |
| 7 | — | — |
| A5 | — | — |
| 15 | — | — |
| D2 | — | — |
| 6 | — | — |
| DAC | — | — |
| 4 | — | — |
| RX | — | — |
| 3 | — | — |
| TX | — | — |
| 22 | — | — |
| VBAT | — | — |
| 5 | — | — |
| WKP | — | — |
| 23 | — | — |
| RST | — | — |
| 14 | SCL | R6.1, U1.7 (SCL) |
| D1 | SCL | R6.1, U1.7 (SCL) |
| 13 | SDA | R5.1, U1.8 (SDA) |
| D0 | SDA | R5.1, U1.8 (SDA) |
| 1 | VIN | C1.1, D1.C, D3.C, R2.1, U2.4 (VIN) |
| VIN | VIN | C1.1, D1.C, D3.C, R2.1, U2.4 (VIN) |
