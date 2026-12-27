# Spark Fun ZOE M8 Q GPS · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access + SPI access + UART serial

Exposes 3.3V, GND, RXI/MOSI, SCL/CLK, SDA/CS, TXO/MISO · connects to U1 U-BLOX_ZOE_M8Q-0-10 / J1 QWIIC_CONNECTORJS-1MM

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, D1.A, J1.2, JP2.2, R2.2, R5.2, U1.24 (VCC), U1.25 (VCC) |
| 6 | GND | B1.-, C1.2, C2.2, C3.2, J1.1, J4.1 (GND), J4.2 (GND), JP1.2, JP4.1, U1.1 (GND), U1.10 (GND), U1.11 (GND) and 19 more in the pin evidence |
| 3 | RXI/MOSI | U1.22 (RXD/MOSI) |
| 7 | SCL/CLK | J1.4, R4.1, U1.32 (SCL/CLK) |
| 8 | SDA/CS | J1.3, R3.1, U1.2 (SDA/CS) |
| 2 | TXO/MISO | U1.21 (TXD/MISO) |
| 1 | unconnected-(J3-Pad1) | — |
| 5 | unconnected-(J3-Pad5) | — |

## J5 · Control and status

Use the control or status pins · Exposes TIMEPULSE, ~{INT}, ~{RESET}, ~{SAFEBOOT} · connects to U1 U-BLOX_ZOE_M8Q-0-10

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | TIMEPULSE | U1.33 (TIMEPULSE) |
| 1 | ~{INT} | U1.43 (PI013/~{EXTINT}) |
| 2 | ~{RESET} | U1.20 (~{RESET}) |
| 4 | ~{SAFEBOOT} | U1.34 (~{SAFEBOOT}) |
