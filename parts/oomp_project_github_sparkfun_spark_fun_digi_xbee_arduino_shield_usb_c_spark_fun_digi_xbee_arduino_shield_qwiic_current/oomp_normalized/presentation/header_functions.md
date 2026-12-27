# Spark Fun Digi XBee Arduino Shield Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Radio control

SCL without SDA. SPI clock, select and PICO are here. POCI is on J6. Check RTS, CTS and sleep.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | B1.D7, J2.20 (DIO0/AD0), S2.1, S2.2 |
| 2 | D1/SCL | J2.19 (SCL/DIO1/AD1), J4.4, Q4.2 (S), R15.1 |
| 3 | D2/SPI_CLK | J2.18 (ATTN/CLK/~{RTS2}/DIO2/AD2) |
| 4 | D3/SPI_!CS! | J2.17 (~{CS}/~{CTS2}/DIO3/AD3) |
| 10 | D4/SPI_PICO | J2.11 (PICO/TX2/DIO4), R10.1 |
| 6 | D5/ASSOCIATE | J2.15 (ASSOCIATE/DIO5), R12.1 |
| 5 | D6/!RTS! | J2.16 (~{RTS}/DIO6) |
| 9 | D7/!CTS! | J2.12 (~{CTS}/DIO7) |
| 8 | D9/!SLEEP! | B1.D6 (*D6), J2.13 (~{SLEEP}/DIO9) |
| 7 | unconnected-(J5-Pad7) | — |

## J6 · Radio serial

D13/TXO and D14/RXI reach J2. POCI alone is not SPI. D11/SDA pairs with SCL on J5.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C7.1, C8.1, C9.1, C10.1, D7.C, I2C_PU0.2, J2.1 (VCC), J4.2, Q5.2 (S), Q7.4 (E), R11.1 |
| 9 | D8/!DTR! | J2.9 (DTR/DIO8) |
| 6 | D10/RSSI_PWM | J2.6 (VUSB/RSSI/DIO10), R2.1 |
| 7 | D11/SDA | J2.7 (D+/SDA/DIO11), J4.3, Q2.2 (S), R14.1 |
| 4 | D12/SPI_POCI | J2.4 (POCI/DIO12) |
| 2 | D13/TXO | J2.2 (DOUT), S4.2 |
| 3 | D14/RXI | J2.3 (DIN/~{CONFIG}), S4.5 |
| 10 | GND | ALED0.1, B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 21 more in the pin evidence |
| 8 | unconnected-(J6-Pad8) | — |
| 5 | !RESET! | C6.1, J2.5 (~{RESET}), S1.1, S1.2 |

## B1 · Arduino host

R3_D1/SCL and R3_D11/SDA use translation. Check serial selection between D_RX/D_TX and D13/D14.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V_R3 | Q3.2 (S), R1.2, R4.2, R5.2, S5.3, S5.6 |
| 5V | 5V | D9.C |
| D7 | D0 | J2.20 (DIO0/AD0), J5.1, S2.1, S2.2 |
| D6 | D9/!SLEEP! | J2.13 (~{SLEEP}/DIO9), J5.8 |
| RX | D13/TXO-R3 | S4.3 |
| TX | D14/RXI-R3 | S4.6 |
| D2 | D_RX | ARX0.2 |
| D3 | D_TX | ATX0.2 |
| D5 | EN-TRANS | Q1.3 (D), R5.1 |
| GND@0 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, IO4.1, J2.10 (GND) and 19 more in the pin evidence |
| GND@1 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, IO4.1, J2.10 (GND) and 19 more in the pin evidence |
| GND@2 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, IO4.1, J2.10 (GND) and 19 more in the pin evidence |
| SCL | R3_D1/SCL | Q4.3 (D), R4.1 |
| SDA | R3_D11/SDA | Q2.3 (D), R1.1 |
| VIN | VIN | — |
| D9 | unconnected-(B1-*D9-PadD9) | — |
| D10 | unconnected-(B1-*D10-PadD10) | — |
| D11 | unconnected-(B1-*D11-PadD11) | — |
| A0 | unconnected-(B1-PadA0) | — |
| A1 | unconnected-(B1-PadA1) | — |
| A2 | unconnected-(B1-PadA2) | — |
| A3 | unconnected-(B1-PadA3) | — |
| A4 | unconnected-(B1-PadA4) | — |
| A5 | unconnected-(B1-PadA5) | — |
| AREF | unconnected-(B1-PadAREF) | — |
| D4 | unconnected-(B1-PadD4) | — |
| D8 | unconnected-(B1-PadD8) | — |
| D12 | unconnected-(B1-PadD12) | — |
| D13 | unconnected-(B1-PadD13) | — |
| IOREF | unconnected-(B1-PadIOREF) | — |
| RES | unconnected-(B1-PadRES) | — |

## J2 · XBee socket

D1 supplies SCL. D2 to D4 and D12 carry SPI. D13 and D14 carry UART. D11 supplies SDA.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C7.1, C8.1, C9.1, C10.1, D7.C, I2C_PU0.2, J4.2, J6.1, Q5.2 (S), Q7.4 (E), R11.1 |
| 20 | D0 | B1.D7, J5.1, S2.1, S2.2 |
| 19 | D1/SCL | J4.4, J5.2, Q4.2 (S), R15.1 |
| 18 | D2/SPI_CLK | J5.3 |
| 17 | D3/SPI_!CS! | J5.4 |
| 11 | D4/SPI_PICO | J5.10, R10.1 |
| 15 | D5/ASSOCIATE | J5.6, R12.1 |
| 16 | D6/!RTS! | J5.5 |
| 12 | D7/!CTS! | J5.9 |
| 9 | D8/!DTR! | J6.9 |
| 13 | D9/!SLEEP! | B1.D6 (*D6), J5.8 |
| 6 | D10/RSSI_PWM | J6.6, R2.1 |
| 7 | D11/SDA | J4.3, J6.7, Q2.2 (S), R14.1 |
| 4 | D12/SPI_POCI | J6.4 |
| 2 | D13/TXO | J6.2, S4.2 |
| 3 | D14/RXI | J6.3, S4.5 |
| 10 | GND | ALED0.1, B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 21 more in the pin evidence |
| 8 | unconnected-(J2-D--Pad8) | — |
| 5 | !RESET! | C6.1, J6.5, S1.1, S1.2 |
