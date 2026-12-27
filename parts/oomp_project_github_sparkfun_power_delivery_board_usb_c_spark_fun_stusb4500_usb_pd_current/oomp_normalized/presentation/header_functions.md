# Spark Fun STUSB4500 USB PD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes GND, POWER_PDO2, POWER_PDO3, SCL, SDA, VDD · connects to U1 STUSB4500 / J4 QWIIC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C6.2, D5.1 (A), D6.1 (A), D7.1 (A), D8.1 (A), J1.GND, J1.GND2 (GND), J4.1, J5.2, J6.2 and 6 more in the pin evidence |
| 5 | POWER_PDO2 | D3.C, U1.P$20 (POWER_OK2) |
| 6 | POWER_PDO3 | D2.C, U1.P$14 (POWER_OK3) |
| 1 | SCL | J4.4, R9.1, U1.P$7 (SCL) |
| 2 | SDA | J4.3, R10.1, U1.P$8 (SDA) |
| 3 | VDD | D4.C, J4.2, JP1.2, R1.2, R2.2, R11.2, R12.2, R13.2, S1.1, S1.2 (1), U1.P$22 (VSYS) |

## J6 · USB PD sink rail

VSNK shares Q1 drain and J5 pin 1. GND provides the return.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C6.2, D5.1 (A), D6.1 (A), D7.1 (A), D8.1 (A), J1.GND, J1.GND2 (GND), J3.4, J4.1, J5.2 and 6 more in the pin evidence |
| 1 | VSNK | C3.1, D8.2 (C), J5.1, Q1.5@1 (D), Q1.5@2 (D), Q1.5@3 (D), R7.1 |

## J7 · USB data

Access the USB data pair · Exposes D+, D-, GND, GPIO, RESET, VIN, ~{ALERT} · connects to J1 USB_C2-LAYER / U1 STUSB4500

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D+ | J1.A6 (D+), J1.B6 (D+) |
| 3 | D- | J1.A7 (D-), J1.B7 (D-) |
| 2 | GND | C1.2, C2.2, C6.2, D5.1 (A), D6.1 (A), D7.1 (A), D8.1 (A), J1.GND, J1.GND2 (GND), J3.4, J4.1, J5.2 and 6 more in the pin evidence |
| 7 | GPIO | D1.C, U1.P$15 (GPIO) |
| 6 | RESET | R8.2, S1.3 (2), S1.4 (2), U1.P$6 (RESET) |
| 1 | VIN | C6.1, D5.2 (C), J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), Q1.1 (S), Q1.2 (S), Q1.3 (S), R3.2, R5.2, U1.P$24 (VDD) |
| 5 | ~{ALERT} | U1.P$19 (ALERT) |
