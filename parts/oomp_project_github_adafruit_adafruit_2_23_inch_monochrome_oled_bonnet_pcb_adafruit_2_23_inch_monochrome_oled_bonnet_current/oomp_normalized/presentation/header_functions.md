# Adafruit 2.23 inch Monochrome OLED Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI1 · Pi OLED control

SCL and SDA serve the OLED alongside 3.3 V and ground. The 5 V label has no other endpoint.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C6.2, C7.2, CONN1.2 (V+), IC1.3 (VCC), L1.P$1 (1), R1.2, SJ1.2, U$33.5 (VDD), U$33.6 (BS1), U1.4 (SHDN) and 1 more in the pin evidence |
| 17 | 3.3V | C1.1, C2.1, C6.2, C7.2, CONN1.2 (V+), IC1.3 (VCC), L1.P$1 (1), R1.2, SJ1.2, U$33.5 (VDD), U$33.6 (BS1), U1.4 (SHDN) and 1 more in the pin evidence |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| 14 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C4.1, C5.1, C6.1, C7.1, C8.1, CONN1.1 (GND), IC1.1 (GND), R2.1, R3.1, R8.1 and 16 more in the pin evidence |
| 7 | RST | IC1.2 (/RESET), R1.1, U$33.9 (RES#) |
| 5 | SCL | CONN1.4 (SCL), U$33.13 (D0) |
| 3 | SDA | CONN1.3 (SDA), U$33.14 (D1), U$33.15 (D2) |
| 24 | unconnected-(RPI1-#SPI_CE0-Pad24) | — |
| 26 | unconnected-(RPI1-#SPI_CE1-Pad26) | — |
| 28 | unconnected-(RPI1-EECLK-Pad28) | — |
| 27 | unconnected-(RPI1-EEDATA-Pad27) | — |
| 29 | unconnected-(RPI1-GPIO5-Pad29) | — |
| 31 | unconnected-(RPI1-GPIO6-Pad31) | — |
| 32 | unconnected-(RPI1-GPIO12-Pad32) | — |
| 33 | unconnected-(RPI1-GPIO13-Pad33) | — |
| 36 | unconnected-(RPI1-GPIO16-Pad36) | — |
| 11 | unconnected-(RPI1-GPIO17-Pad11) | — |
| 12 | unconnected-(RPI1-GPIO18-Pad12) | — |
| 35 | unconnected-(RPI1-GPIO19-Pad35) | — |
| 38 | unconnected-(RPI1-GPIO20-Pad38) | — |
| 40 | unconnected-(RPI1-GPIO21-Pad40) | — |
| 15 | unconnected-(RPI1-GPIO22-Pad15) | — |
| 16 | unconnected-(RPI1-GPIO23-Pad16) | — |
| 18 | unconnected-(RPI1-GPIO24-Pad18) | — |
| 22 | unconnected-(RPI1-GPIO25-Pad22) | — |
| 37 | unconnected-(RPI1-GPIO26-Pad37) | — |
| 13 | unconnected-(RPI1-GPIO27-Pad13) | — |
| 10 | unconnected-(RPI1-RXD-Pad10) | — |
| 21 | unconnected-(RPI1-SPI_MISO-Pad21) | — |
| 19 | unconnected-(RPI1-SPI_MOSI-Pad19) | — |
| 23 | unconnected-(RPI1-SPI_SCLK-Pad23) | — |
| 8 | unconnected-(RPI1-TXD-Pad8) | — |
