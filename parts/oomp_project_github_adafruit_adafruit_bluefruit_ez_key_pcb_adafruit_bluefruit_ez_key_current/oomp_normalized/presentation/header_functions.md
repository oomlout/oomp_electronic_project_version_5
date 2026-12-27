# Adafruit Bluefruit EZ Key · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial and pairing

TXD and RXD_5V share RESET, PAIR_2, ACT_LED and RTS.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | +3V3 | C1.1, R1.1, R4.2, SW1.1 (P), SW1.3 (P1), U1.12 (3.3V), U2.5 (OUT) |
| 9 | +5V | C4.1, JP3.6, U2.1 (IN), U2.3 (EN) |
| 5 | ACT_LED | R2.2, U1.10 (AIO_1) |
| 10 | GND | C1.2, C4.2, JP3.1, LED1.C, R3.2, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND), U2.2 (GND) |
| 11 | GND | C1.2, C4.2, JP3.1, LED1.C, R3.2, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND), U2.2 (GND) |
| 12 | GND | C1.2, C4.2, JP3.1, LED1.C, R3.2, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND), U2.2 (GND) |
| 8 | GND | C1.2, C4.2, JP3.1, LED1.C, R3.2, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND), U2.2 (GND) |
| 4 | PAIR_2 | R5.2, SW1.2 (S), SW1.4 (S1) |
| 6 | RESET | R1.2, U1.11 (RESET) |
| 3 | RTS | LED2.A, U1.4 (RTS) |
| 2 | RXD_5V | D1.C |
| 1 | TXD | U1.1 (TXD) |

## JP2 · Key inputs

The row runs from PIO_11 on pin 1 to PIO_0 on pin 12 of the row.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | Net-(U1-PIO_0) | U1.23 (PIO_0) |
| 11 | Net-(U1-PIO_1) | U1.24 (PIO_1) |
| 10 | Net-(U1-PIO_2) | U1.25 (PIO_2) |
| 9 | Net-(U1-PIO_3) | U1.26 (PIO_3) |
| 8 | Net-(U1-PIO_4) | U1.27 (PIO_4) |
| 7 | Net-(U1-PIO_5) | U1.28 (PIO_5) |
| 6 | Net-(U1-PIO_6) | U1.29 (PIO_6) |
| 5 | Net-(U1-PIO_7) | U1.30 (PIO_7) |
| 4 | Net-(U1-PIO_8) | U1.31 (PIO_8) |
| 3 | Net-(U1-PIO_9) | U1.32 (PIO_9) |
| 2 | Net-(U1-PIO_10) | U1.33 (PIO_10) |
| 1 | Net-(U1-PIO_11) | U1.34 (PIO_11) |

## JP3 · SPI and control

CLK, MOSI, MISO and CS reach U1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | +5V | C4.1, JP1.9, U2.1 (IN), U2.3 (EN) |
| 2 | CLK | U1.19 (SPI_CLK) |
| 5 | CS | U1.16 (SPI_CS) |
| 1 | GND | C1.2, C4.2, JP1.10, JP1.11, JP1.12, JP1.8, LED1.C, R3.2, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND) and 1 more in the pin evidence |
| 3 | MISO | U1.18 (SPI_MISO) |
| 4 | MOSI | U1.17 (SPI_MOSI) |
