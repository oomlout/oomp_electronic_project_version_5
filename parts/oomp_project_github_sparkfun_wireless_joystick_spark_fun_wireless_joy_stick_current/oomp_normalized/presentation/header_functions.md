# Spark Fun Wireless Joy Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Gauge bus

U8 SCL/SDA meet U6 with R10/R11 and the JP2 bias option. Includes 3.3V and ground.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, J2.1, JP2.2, R4.2, R7.2, R12.1, U1.H3 (H-), U1.V3 (V-), U2.H3 (H-), U2.V3 (V-), U4.5 (OUT), U5.1 (VDD) and 10 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J2.2, J2.3, J5.1 (-), J6.1 and 38 more in the pin evidence |
| 4 | SCL | R11.2, U6.7 (SCL), U8.32 (PA23(I2C/SER3:0+)) |
| 3 | SDA | R10.2, U6.8 (SDA), U8.31 (PA22(I2C/SER3:0+)) |

## J6 · Battery access

VBAT and ground shared with J5 and U7, monitored via U6.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J2.2, J2.3, J4.1, J5.1 (-) and 38 more in the pin evidence |
| 2 | VBAT | C6.1, D6.A, J5.2 (+), R5.1, U7.3 (VBAT) |

## J2 · SPI breakout

U8 SPI_MISO, SPI_MOSI and SPI_SCK with 3.3V and two returns. No CS pin.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, J4.2, JP2.2, R4.2, R7.2, R12.1, U1.H3 (H-), U1.V3 (V-), U2.H3 (H-), U2.V3 (V-), U4.5 (OUT), U5.1 (VDD) and 10 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J4.1, J5.1 (-), J6.1, R8.1 and 37 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J4.1, J5.1 (-), J6.1, R8.1 and 37 more in the pin evidence |
| 6 | SPI_MISO | U8.21 (PA12(I2C/SER2:0+)) |
| 4 | SPI_MOSI | U8.19 (PB10(SER4:2+)) |
| 5 | SPI_SCK | U8.20 (PB11(SER4:3+)) |

## J3 · GPIO and analog

A4/A5 and D10-13 lead to U8. D13 also drives D5 through R16.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | U8.10 (PA05(AIN5/SER0:1/TC0:1)) |
| 2 | A5 | U8.47 (PB02(AIN10/SER5:0)) |
| 3 | D10 | U8.27 (PA18(SER1:2+)) |
| 4 | D11 | U8.25 (PA16(I2C/SER1:0+)) |
| 5 | D12 | U8.28 (PA19(SER1:3+)) |
| 6 | D13 | R16.2, U8.26 (PA17(I2C/SER1:1+)) |

## J7 · SWD programming

Access ATSAMD21G-A U8 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, J2.1, J4.2, JP2.2, R4.2, R7.2, R12.1, U1.H3 (H-), U1.V3 (V-), U2.H3 (H-), U2.V3 (V-), U4.5 (OUT) and 10 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J2.2, J2.3, J4.1, J5.1 (-) and 37 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J2.2, J2.3, J4.1, J5.1 (-) and 37 more in the pin evidence |
| 4 | SWCLK | TP3.P$1 (1), U8.45 (PA30(SWCLK/SER1:2+)) |
| 2 | SWDIO | TP2.P$1 (1), U8.46 (PA31(SWDIO/SER1:3+)) |
| 9 | unconnected-(J7-GNDDTCT-Pad9) | — |
| 7 | unconnected-(J7-KEY-Pad7) | — |
| 8 | unconnected-(J7-NC/TDI-Pad8) | — |
| 6 | unconnected-(J7-SWO/TDO-Pad6) | — |
| 10 | !RESET | R13.1, S8.1, S8.2 (1), TP4.P$1 (1), U8.40 (~{RESET}) |

## U5 · XBee socket

DIN/DOUT access U8 D0/RXI and D1/TXO with supply and return. Other functions depend on the fitted module.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, J2.1, J4.2, JP2.2, R4.2, R7.2, R12.1, U1.H3 (H-), U1.V3 (V-), U2.H3 (H-), U2.V3 (V-), U4.5 (OUT) and 10 more in the pin evidence |
| 2 | D0/RXI | U8.16 (PA11(AIN19/SER0:3+)) |
| 3 | D1/TXO | U8.15 (PA10(AIN18/SER0:2+)) |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.GND1 (GND), J2.2, J2.3, J4.1, J5.1 (-) and 38 more in the pin evidence |
| 12 | unconnected-(U5-CTS-Pad12) | — |
| 20 | unconnected-(U5-DIO0-Pad20) | — |
| 19 | unconnected-(U5-DIO1-Pad19) | — |
| 18 | unconnected-(U5-DIO2-Pad18) | — |
| 17 | unconnected-(U5-DIO3-Pad17) | — |
| 11 | unconnected-(U5-DIO4-Pad11) | — |
| 15 | unconnected-(U5-DIO5-Pad15) | — |
| 13 | unconnected-(U5-DIO9-Pad13) | — |
| 7 | unconnected-(U5-DIO11-Pad7) | — |
| 4 | unconnected-(U5-DIO12-Pad4) | — |
| 9 | unconnected-(U5-DTR-Pad9) | — |
| 8 | unconnected-(U5-RES-Pad8) | — |
| 14 | unconnected-(U5-RES-Pad14) | — |
| 5 | unconnected-(U5-RESET-Pad5) | — |
| 6 | unconnected-(U5-RSSI-Pad6) | — |
| 16 | unconnected-(U5-RTS-Pad16) | — |
