# Photon IMU Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control contacts

DEN_A/G, DRDY_M and interrupts reach U1.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DEN_A/G | U1.13 (DEN_A/G) |
| 1 | DRDY_M | U1.9 (DRDY_M) |
| 3 | INT1_A/G | U1.11 (INT1_A/G) |
| 4 | INT2_A/G | U1.12 (INT2_A/G) |
| 2 | INT_M | U1.10 (INT_M) |

## JP1 · Photon sensor buses

SCL, SDA and the SPI clock and data lines reach the module alongside SS and SS2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/host/photon`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.14 (RES), U1.15 (RES), U1.16 (RES), U1.17 (RES), U1.18 (RES), U1.19 (GND), U1.20 (GND) |
| 21 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.14 (RES), U1.15 (RES), U1.16 (RES), U1.17 (RES), U1.18 (RES), U1.19 (GND), U1.20 (GND) |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.14 (RES), U1.15 (RES), U1.16 (RES), U1.17 (RES), U1.18 (RES), U1.19 (GND), U1.20 (GND) |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.14 (RES), U1.15 (RES), U1.16 (RES), U1.17 (RES), U1.18 (RES), U1.19 (GND), U1.20 (GND) |
| 8 | MISO | SJ5.1, SJ6.1 |
| A4 | MISO | SJ5.1, SJ6.1 |
| 7 | MOSI | SJ8.1 |
| A5 | MOSI | SJ8.1 |
| 19 | — | — |
| D6 | — | — |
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
| 15 | — | — |
| D2 | — | — |
| 6 | — | — |
| DAC | — | — |
| 4 | — | — |
| RX | — | — |
| 3 | — | — |
| TX | — | — |
| 1 | — | — |
| VIN | — | — |
| 5 | — | — |
| WKP | — | — |
| 23 | — | — |
| RST | — | — |
| 9 | SCK | SJ7.1 |
| A3 | SCK | SJ7.1 |
| 14 | SCL | R5.2, SJ7.2, SJ7.3, U1.2 (SCL/SPC) |
| D1 | SCL | R5.2, SJ7.2, SJ7.3, U1.2 (SCL/SPC) |
| 13 | SDA | R6.2, SJ8.2, SJ8.3, U1.4 (SDA/SDI/SDO) |
| D0 | SDA | R6.2, SJ8.2, SJ8.3, U1.4 (SDA/SDI/SDO) |
| 10 | SS | SJ1.1 |
| A2 | SS | SJ1.1 |
| 11 | SS2 | SJ4.1 |
| A1 | SS2 | SJ4.1 |
| 22 | VBAT | — |
| VBAT | VBAT | — |
| 24 | VDD | C1.1, C2.1, C4.1, R1.1, R2.1, R3.1, R4.1, R5.1, R6.1, U1.1 (VDDIO), U1.22 (VDD), U1.23 (VDD) and 1 more in the pin evidence |
| 3V3 | VDD | C1.1, C2.1, C4.1, R1.1, R2.1, R3.1, R4.1, R5.1, R6.1, U1.1 (VDDIO), U1.22 (VDD), U1.23 (VDD) and 1 more in the pin evidence |
