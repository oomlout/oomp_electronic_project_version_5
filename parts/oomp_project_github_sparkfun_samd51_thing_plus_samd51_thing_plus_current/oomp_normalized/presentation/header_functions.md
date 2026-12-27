# SAMD51 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Thing Plus SPI

MISO, MOSI and SCK reach U2 with A0 to A5, D0, D1, D4, reset, 3.3V and ground.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C8.1, C9.1, C10.1, C11.1, J3.2, JP1.2, L1.1, R1.2, R4.2, U2.21 (VDDIO0), U2.34 (VDDIO1) and 6 more in the pin evidence |
| 5 | A0 | U2.3 (PA02) |
| 6 | A1 | U2.11 (PB08) |
| 7 | A2 | U2.12 (PB09) |
| 8 | A3 | U2.13 (PA04) |
| 9 | A4 | U2.14 (PA05) |
| 10 | A5 | U2.63 (PB02) |
| 14 | D0 | U2.30 (PA13) |
| 15 | D1 | U2.29 (PA12) |
| 16 | D4 | U2.15 (PA06) |
| 4 | GND | C1.2, C2.2, C3.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 17 more in the pin evidence |
| 13 | MISO | U2.24 (PB11) |
| 12 | MOSI | U2.25 (PB12) |
| 11 | SCK | U2.26 (PB13) |
| 3 | unconnected-(J2-Pad3) | — |
| 1 | !RESET | R1.1, S1.4, U2.52 (~{RESET}) |

## J1 · Thing Plus I/O

SCL and SDA reach J3 with D5, D6, D9 to D13, EN and battery and USB rails on J1.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | U2.32 (PA15) |
| 9 | D6 | U2.41 (PA20) |
| 8 | D9 | U2.16 (PA07) |
| 7 | D10 | U2.37 (PA18) |
| 6 | D11 | U2.35 (PA16) |
| 5 | D12 | U2.38 (PA19) |
| 4 | D13 | D4.A, U2.36 (PA17) |
| 2 | EN | R2.1, U3.3 (EN) |
| 11 | SCL | J3.4, R5.1, U2.44 (PA23) |
| 12 | SDA | J3.3, R9.1, U2.43 (PA22) |
| 1 | V_BATT | C6.1, J4.2 (+), Q1.3 (D), U1.3 (VBAT) |
| 3 | V_USB | C19.1, D2.A, J6.VBUS, Q1.1 (G), R3.1, R7.2, U1.4 (VIN) |
