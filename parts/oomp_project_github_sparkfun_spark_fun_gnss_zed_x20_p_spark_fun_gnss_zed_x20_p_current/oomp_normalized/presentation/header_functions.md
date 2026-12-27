# SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Mode select I/O

RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C2.1, C5.1, C8.1, D5.2 (A), D8.4 (K3), J4.2 (Pin_2), J7.2 (Pin_2), J9.2 (Pin_2), JP2.2 (B), JP4.1 (A), JP5.2 (B), JP8.2 (B) and 5 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.2, C3.2, C5.2, C7.2, C8.2, C9.2, C13.2, D1.1 (K), D3.1 (A1), D4.1 (K) and 75 more in the pin evidence |
| 3 | RX1/PICO | D10.3 (K2), U5.43 (RX1/PICO) |
| 5 | RX2 | D8.1 (K1), R8.2, U5.26 (RX2) |
| 1 | SCL/SCK | D10.5 (K4), J4.4 (Pin_4), J7.4 (Pin_4), J9.4 (Pin_4), R12.2, U5.45 (SCL/SCK) |
| 4 | SDA/~{CS} | D10.4 (K3), J4.3 (Pin_3), J7.3 (Pin_3), J9.3 (Pin_3), R13.2, U5.44 (SDA/~{CS}) |
| 2 | TX1/POCI | D10.1 (K1), U5.42 (TX1/POCI) |
| 6 | TX2 | D8.3 (K2), J2.2 (Pin_2), J8.2 (Pin_2), U5.27 (TX2) |
| 8 | VIN | D7.2 (A) |

## J9 · Shared I2C

SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C5.1, C8.1, D5.2 (A), D8.4 (K3), J3.7 (Pin_7), J4.2 (Pin_2), J7.2 (Pin_2), JP2.2 (B), JP4.1 (A), JP5.2 (B), JP8.2 (B) and 5 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C5.2, C7.2, C8.2, C9.2, C13.2, D1.1 (K), D3.1 (A1), D4.1 (K) and 75 more in the pin evidence |
| 4 | SCL/SCK | D10.5 (K4), J3.1 (Pin_1), J4.4 (Pin_4), J7.4 (Pin_4), R12.2, U5.45 (SCL/SCK) |
| 3 | SDA/~{CS} | D10.4 (K3), J3.4 (Pin_4), J4.3 (Pin_3), J7.3 (Pin_3), R13.2, U5.44 (SDA/~{CS}) |

## J11 · Timing and control

3V3_EN to U2. EVENT to U5. GEO_STAT to U5. PPS to U5. RTK_STAT to U5. ~{RESET} to U5.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3V3_EN | D12.4 (K3), R9.1, U2.3 (EN) |
| 6 | EVENT | D12.5 (K4), U5.51 (EXTINT) |
| 1 | GEO_STAT | D9.1 (K), D13.4 (K3), U5.19 (GEO_STAT) |
| 3 | PPS | D12.3 (K2), JP3.2 (B), U5.53 (TIMEPULSE) |
| 2 | RTK_STAT | D2.1 (K), D13.5 (K4), U5.20 (RTK_STAT) |
| 4 | ~{RESET} | D12.1 (K1), U5.49 (~{RESET}) |

## J2 · Receiver UART

HV-RX2 and TX2 use distinct paths. Check JP4 for VOUT and confirm permissible levels.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C5.2, C7.2, C8.2, C9.2, C13.2, D1.1 (K), D3.1 (A1), D4.1 (K) and 75 more in the pin evidence |
| 3 | HV-RX2 | J8.3 (Pin_3), R8.1 |
| 2 | TX2 | D8.3 (K2), J3.6 (Pin_6), J8.2 (Pin_2), U5.27 (TX2) |
| 4 | VOUT | J8.1 (Pin_1), JP4.2 (B) |
| 1 | unconnected-(J2-Pin_1-Pad1) | — |
| 5 | unconnected-(J2-Pin_5-Pad5) | — |
