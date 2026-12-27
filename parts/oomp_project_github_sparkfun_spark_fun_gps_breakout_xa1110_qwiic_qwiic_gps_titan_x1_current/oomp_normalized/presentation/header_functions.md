# Qwiic GPS Titan X1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 Qwiic Right Angle / J4 Qwiic Right Angle

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.2, D2.A, FB1.1, J2.2, J4.2, JP1.2, L1.2, R2.2 |
| 1 | GND | B1.-, C1.2, C2.2, C3.2, C4.1, D1.C, J1.1 (GND), J1.2 (GND), J2.1, J4.1, R1.1, U1.1 (GND) and 8 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, R7.1, U1.14 (SCL) |
| 3 | SDA | J2.3, J4.3, R8.1, U1.13 (SDA) |

## J5 · Control and status

Use the control or status pins · Exposes INT · connects to U1 Titan X1 GPS

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U1.16 (INT) |

## J7 · UART serial

Connect serial transmit and receive lines · Exposes PPS, RX, TX, WAKE, ~{RESET} · connects to U1 Titan X1 GPS / R2 10k

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | PPS | JP5.2, U1.21 (1PPS) |
| 4 | RX | R3.2 |
| 5 | TX | R6.2 |
| 1 | WAKE | R1.2, U1.12 (WAKE_UP) |
| 2 | ~{RESET} | R2.1, U1.22 (~{RESET}) |
