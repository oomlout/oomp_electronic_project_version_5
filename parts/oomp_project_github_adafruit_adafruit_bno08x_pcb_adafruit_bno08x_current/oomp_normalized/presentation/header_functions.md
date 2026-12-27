# Adafruit BNO08x · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Shared I²C and UART pins

SCL/SCK/RX and SDA/MISO/TX expose alternate functions. SPI also needs MOSI and chip select on another row.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C5.1, Q2.2 (G), Q2.5 (G), R2.5 (2), R3.3 (1), R3.5 (2), U1.28 (VDDIO), U1.3 (VDD), U2.5 (OUT), U3.1 (VCC) |
| 3 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 12 more in the pin evidence |
| 6 | INT | U1.14 (H_INTN) |
| 4 | SCL/SCK/RX | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R4.4 (1) |
| 5 | SDA/MISO/TX | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R4.3 (1) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R2.6 (2), R4.5 (2), R4.6 (2), R4.7 (2), R4.8 (2), SJ1.1, SJ2.1, U2.1 (IN), U2.3 (EN) |

## JP2 · Control and status

Use the control or status pins · Exposes BOOT, CS, MOSI, PS0, PS1, RST · connects to U3 74AHC4050

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BOOT | R2.3 (1), U3.7 (3A) |
| 6 | CS | R4.1, U3.9 (4A) |
| 5 | MOSI | R3.7 (2), U3.11 (5A) |
| 2 | PS0 | R2.2 (1), SJ2.2, U3.3 (1A) |
| 3 | PS1 | R2.1, SJ1.2, U3.5 (2A) |
| 4 | RST | R4.2 (1), U3.14 (6A) |
