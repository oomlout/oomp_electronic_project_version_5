# Spark Fun u blox SAM M10 Q · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, PPS, SCL, SDA, ~{RESET} and more · connects to U1 U-BLOX_SAM_M10Q-00B_100_PASTE / J1 Qwiic Right Angle

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, D2.A, I2CPUR0.2, J1.2, J2.2, J4.3, PWRLED0.2, U1.17 (VCC), U1.2 (VCC_IO) |
| 4 | GND | BT1.-, C1.2, C2.2, D1.C, D3.C, J1.1, J2.1, J4.1, J4.2, U1.1 (GND), U1.10 (GND), U1.11 (GND) and 6 more in the pin evidence |
| 5 | INT | U1.19 (INT) |
| 8 | PPS | PPSLED0.2, U1.7 (TPULSE) |
| 1 | SCL | J1.4, J2.4, R5.2, R8.1 |
| 2 | SDA | J1.3, J2.3, R4.2, R9.1 |
| 7 | ~{RESET} | U1.18 (~{RST}) |
| 6 | ~{SAFE} | U1.8 (~{SAFEBOOT}) |

## J4 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RXI, TXO

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, D2.A, I2CPUR0.2, J1.2, J2.2, J3.3, PWRLED0.2, U1.17 (VCC), U1.2 (VCC_IO) |
| 1 | GND | BT1.-, C1.2, C2.2, D1.C, D3.C, J1.1, J2.1, J3.4, U1.1 (GND), U1.10 (GND), U1.11 (GND), U1.15 (GND) and 5 more in the pin evidence |
| 2 | GND | BT1.-, C1.2, C2.2, D1.C, D3.C, J1.1, J2.1, J3.4, U1.1 (GND), U1.10 (GND), U1.11 (GND), U1.15 (GND) and 5 more in the pin evidence |
| 4 | RXI | R7.2 |
| 5 | TXO | R6.2 |
| 6 | unconnected-(J4-Pad6) | — |
