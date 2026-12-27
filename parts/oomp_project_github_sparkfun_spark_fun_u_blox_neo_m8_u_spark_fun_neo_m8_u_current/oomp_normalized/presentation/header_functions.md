# Spark Fun NEO M8 U · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL/SCK, SDA/~{CS} · connects to J3 Qwiic Right Angle / J4 Qwiic Right Angle

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.2, D3.A, J3.2, J4.2, J6.3, JP1.2, JP2.2, R3.2, U1.23 (VCC), U1.7 (VDD_USB), U2.5 (OUT) |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.1, D1.C, D2.C, D4.2, J3.1, J4.1, J5.GND and 13 more in the pin evidence |
| 4 | SCL/SCK | J3.4, J4.4, J6.7, R4.1, R9.2 |
| 3 | SDA/~{CS} | J3.3, J4.3, J6.4, R7.1, R8.2 |

## J2 · Clock output

Access the timing signal · Exposes EXT_INT, PPS, TP2/~{SAFE}, ~{RESET} · connects to U1 U-BLOX_MEO-M8U

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | EXT_INT | U1.4 (EXT_INT) |
| 1 | PPS | JP3.2, U1.3 (TIMEPULSE) |
| 3 | TP2/~{SAFE} | U1.1 (~{SAFEBOOT}) |
| 2 | ~{RESET} | U1.8 (~{RST}) |

## J6 · I²C access + SPI access + UART serial

Exposes 3.3V, 5V, GND, RXI/MOSI, SCL/SCK, SDA/~{CS}, TXO/MISO · connects to J1 CONN_041X04_NO_SILK / J3 Qwiic Right Angle

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/serial`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, C5.2, D3.A, J1.2, J3.2, J4.2, JP1.2, JP2.2, R3.2, U1.23 (VCC), U1.7 (VDD_USB), U2.5 (OUT) |
| 2 | 5V | C2.1, D4.5, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), U2.1 (IN), U2.3 (EN) |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.1, D1.C, D2.C, D4.2, J1.1, J3.1, J4.1 and 13 more in the pin evidence |
| 5 | RXI/MOSI | R11.2 |
| 7 | SCL/SCK | J1.4, J3.4, J4.4, R4.1, R9.2 |
| 4 | SDA/~{CS} | J1.3, J3.3, J4.3, R7.1, R8.2 |
| 6 | TXO/MISO | R10.2 |
