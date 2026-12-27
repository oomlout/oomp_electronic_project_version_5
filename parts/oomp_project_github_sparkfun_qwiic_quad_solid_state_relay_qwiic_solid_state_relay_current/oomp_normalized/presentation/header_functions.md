# Qwiic Solid State Relay · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I2C and supply

SCL/SCK and SDA/MOSI share programming pins. J9 adds MISO and reset.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C5.1, D11.A, I2C0.2, J2.2, J3.2, J9.2, K1.3 (+), K2.3 (+), K3.3 (+), K4.3 (+), R1.2, R4.2 and 4 more in the pin evidence |
| 4 | GND | ADR0.2, C5.2, J2.1, J3.1, J9.6, PWR0.1, Q1.2 (E), Q2.2 (E), Q3.2 (E), Q4.2 (E), U4.14 (GND) |
| 1 | SCL/SCK | J2.4, J3.4, J9.3, R15.2, U4.9 ((SCL/SCK/A4)4) |
| 2 | SDA/MOSI | J2.3, J3.3, J9.4, R14.2, U4.7 ((RX/SDA/MOSI/A6)~{6}) |

## J4 · Control and status

Use the control or status pins · Exposes ~{RESET} · connects to J9 AVR_SPI_PROG_3X2TESTPOINTS / R17 4.7k

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RESET} | J9.5, R17.2, U4.4 ((~{RESET})11) |
