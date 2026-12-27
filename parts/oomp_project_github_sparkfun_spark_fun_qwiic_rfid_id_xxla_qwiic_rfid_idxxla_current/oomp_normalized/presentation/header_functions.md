# Qwiic RFID IDXXLA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I2C and supply

SCL/SCK and SDA/MOSI share programming pins. J8 adds MISO and reset.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, D2.A, I2C0.2, J2.2, J4.2, J8.2, LS1.+ (1), R1.2, R2.2, R3.2, U1.1 (VCC), U2.11 (VCC) and 1 more in the pin evidence |
| 1 | GND | C1.2, D1.C, J2.1, J4.1, J8.6, JP7.1, Q1.2 (E), U1.14 (GND), U2.1 (GND), U2.7 (FS) |
| 4 | SCL/SCK | J2.4, J4.4, J8.3, R5.1, U1.9 ((SCL/SCK/A4)4) |
| 3 | SDA/MOSI | J2.3, J4.3, J8.4, R4.1, U1.7 ((RX/SDA/MOSI/A6)~{6}) |

## J1 · RFID antenna 1

ANT1 reaches the corresponding U2 reader contact.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT1 | U2.3 (ANT1) |

## J5 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U1 ATTINY84-ARDUINO

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | JP8.1, U1.10 ((A3)3) |

## J6 · RFID antenna 2

ANT2 reaches the corresponding U2 reader contact.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT2 | U2.4 (ANT2) |

## J7 · Control and status

Use the control or status pins · Exposes ~{RST} · connects to J8 AVR_SPI_PROG_3X2TESTPOINTS / R2 10k

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RST} | J8.5, R2.1, U1.4 ((~{RESET})11) |
