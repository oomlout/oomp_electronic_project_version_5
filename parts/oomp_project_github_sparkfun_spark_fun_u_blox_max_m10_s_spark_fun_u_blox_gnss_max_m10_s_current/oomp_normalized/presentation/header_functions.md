# Spark Fun u blox GNSS MAX M10 S · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 Qwiic Right Angle / J4 Qwiic Right Angle

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | D2.A, J2.2, J4.2, J5.2, JP5.2, MEAS0.2, MEAS0.4 (2), PWR0.2, U1.7 (V_IO), U1.8 (VCC) |
| 1 | GND | B1.-, C1.2, C3.2, D1.C, D10.2, E1.GND@0 (GND), E1.GND@1 (GND), E1.GND@2 (GND), E1.GND@3 (GND), J1.6 (GND), J2.1, J4.1 and 5 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, R4.2, R7.1 |
| 3 | SDA | J2.3, J4.3, R2.2, R8.1 |

## J5 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, INT, PPS, RXI, TXO, ~{RESET} and more · connects to J1 USB-to-Serial / R19 33

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | D2.A, J2.2, J3.2 (VCC), J4.2, JP5.2, MEAS0.2, MEAS0.4 (2), PWR0.2, U1.7 (V_IO), U1.8 (VCC) |
| 1 | GND | B1.-, C1.2, C3.2, D1.C, D10.2, E1.GND@0 (GND), E1.GND@1 (GND), E1.GND@2 (GND), E1.GND@3 (GND), J1.6 (GND), J2.1, J3.1 (GND) and 5 more in the pin evidence |
| 7 | INT | R18.2 |
| 6 | PPS | PPS_LED0.2, R21.2 |
| 5 | RXI | J1.3 (TXO), R6.2 |
| 4 | TXO | J1.2 (RXI), R3.2 |
| 8 | ~{RESET} | R19.2 |
| 3 | ~{SAFE} | R20.2 |

## J1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | B1.-, C1.2, C3.2, D1.C, D10.2, E1.GND@0 (GND), E1.GND@1 (GND), E1.GND@2 (GND), E1.GND@3 (GND), J2.1, J3.1 (GND), J4.1 and 5 more in the pin evidence |
| 4 | Net-(J1-VCC) | MEAS0.1, MEAS0.3 (1) |
| 3 | RXI | J5.5, R6.2 |
| 2 | TXO | J5.4, R3.2 |
| 5 | unconnected-(J1-CTS-Pad5) | — |
| 1 | unconnected-(J1-DTR-Pad1) | — |
