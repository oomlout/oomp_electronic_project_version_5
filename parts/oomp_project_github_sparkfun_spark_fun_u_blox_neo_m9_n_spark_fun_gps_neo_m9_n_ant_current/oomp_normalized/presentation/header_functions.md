# Spark Fun GPS NEO M9 N ANT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL/SCK, SDA/~{CS} · connects to J1 CONN_07NO_SILK / J2 Qwiic Right Angle

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.2, D2.A, J1.3, J2.2, J4.2, JP5.2, PWR\0.2, R15.2, R16.2, U1.23 (VCC), U1.7 (VDD_USB) and 1 more in the pin evidence |
| 1 | GND | B1.-, C3.2, C4.2, C5.1, C6.2, D3.2, J1.1, J2.1, J3.GND, J3.GND2 (GND), J4.1, LED1.C and 12 more in the pin evidence |
| 4 | SCL/SCK | J1.7, J2.4, J4.4, R4.2, R7.1 |
| 3 | SDA/~{CS} | J1.4, J2.3, J4.3, R2.2, R8.1 |

## JP15 · Clock output

Access the timing signal · Exposes INT, PPS, ~{RESET}, ~{SAFE} · connects to U1 U-BLOX_NEO-M9N

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U1.4 (EXT_INT) |
| 4 | PPS | PPS0.2, U1.3 (TIMEPULSE) |
| 3 | ~{RESET} | U1.8 (~{RST}) |
| 2 | ~{SAFE} | U1.1 (~{SAFEBOOT}) |

## J1 · I²C access + SPI access + UART serial

Exposes 3.3V, 5V, GND, RXI/MOSI, SCL/SCK, SDA/~{CS}, TXO/MISO · connects to J2 Qwiic Right Angle / J4 Qwiic Right Angle

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/serial`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, C5.2, D2.A, J2.2, J4.2, J5.2, JP5.2, PWR\0.2, R15.2, R16.2, U1.23 (VCC), U1.7 (VDD_USB) and 1 more in the pin evidence |
| 2 | 5V | C6.1, D3.5, J3.VBUS1 (VBUS), J3.VBUS2 (VBUS), U2.1 (IN), U2.3 (EN) |
| 1 | GND | B1.-, C3.2, C4.2, C5.1, C6.2, D3.2, J2.1, J3.GND, J3.GND2 (GND), J4.1, J5.1, LED1.C and 12 more in the pin evidence |
| 5 | RXI/MOSI | R6.2 |
| 7 | SCL/SCK | J2.4, J4.4, J5.4, R4.2, R7.1 |
| 4 | SDA/~{CS} | J2.3, J4.3, J5.3, R2.2, R8.1 |
| 6 | TXO/MISO | R3.2 |
