# CC3000 Wi Fi Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Debug serial

WIFI_RX and WIFI_TX reach U5 with GND.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP2.9, L1.2, L2.2, R2.1 and 27 more in the pin evidence |
| 2 | WIFI_RX | U5.P$8 (WL_RS232_RX) |
| 1 | WIFI_TX | U5.P$6 (WL_RS232_TX) |

## JP2 · Wi-Fi control

SCK, MOSI, CS and EN pass through U3. MISO and INT are direct 3.3V nets.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C2.1, C4.1, C5.1, R1.2, R3.2, R4.2, U1.2 (OUT), U1.4 (OUT), U3.1 (VCC), U5.P$19 (VBAT_IN), U5.P$23 (VIO_HOST) |
| 4 | CS_5V | U3.11 (5A) |
| 1 | EN_5V | U3.3 (1A) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, L1.2, L2.2, R2.1 and 27 more in the pin evidence |
| 3 | INT_3.3V | U5.P$14 (SPI_IRQ) |
| 5 | MISO_3.3V | U5.P$13 (SPI_DOUT) |
| 6 | MOSI_5V | U3.7 (3A) |
| 2 | SCK_5V | U3.5 (2A) |
| 8 | VCC | C1.1, C3.1, U1.3 (IN) |
