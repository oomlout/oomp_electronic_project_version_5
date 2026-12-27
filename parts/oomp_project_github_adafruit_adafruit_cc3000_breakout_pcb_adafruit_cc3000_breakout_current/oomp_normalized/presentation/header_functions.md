# Adafruit CC3000 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Radio serial

TXD_3V and RXD_3V reach U1 directly with GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, JP3.9, L1.1, L2.1, R1.1, R2.1, U$35.P$1 (GND), U$35.P$2 (GND) and 27 more in the pin evidence |
| 3 | RXD_3V | U1.8 (WL_RS232_RX) |
| 2 | TXD_3V | U1.6 (WL_RS232_TX) |

## JP3 · Wi-Fi control

MOSI, CLK, CS and VBAT_EN pass through U3. MISO and IRQ are direct 3V nets.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, JP1.1, L1.1, L2.1, R1.1, R2.1, U$35.P$1 (GND), U$35.P$2 (GND) and 27 more in the pin evidence |
| 6 | SPI_CLK_5V | U3.9 (4A) |
| 3 | SPI_CS_5V | R3.2, U3.14 (6A) |
| 1 | SPI_IRQ_3V | U1.14 (SPI_IRQ) |
| 5 | SPI_MISO_3V | U1.13 (SPI_DOUT) |
| 4 | SPI_MOSI_5V | U3.11 (5A) |
| 8 | VBAT | C4.1, C5.1, C7.1, C8.1, LED1.A, R3.1, U1.19 (VBAT_IN), U1.23 (VIO_HOST), U2.2 (OUT), U2.4 (OUT), U3.1 (VCC) |
| 2 | VBAT_EN_5V | R2.2, U3.7 (3A) |
| 7 | VIN | C6.1, FB1.1 (P$1) |
