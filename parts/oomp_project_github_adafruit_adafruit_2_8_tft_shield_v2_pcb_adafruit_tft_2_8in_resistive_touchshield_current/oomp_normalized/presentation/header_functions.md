# Adafruit TFT 2.8in Resistive Touchshield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## ARD0 · Arduino display

ICSP links route SPI to TFT and SD via U3 with direct MISO return. SCL and SDA reach the touch bus through MOSFETs.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C5.1, R1.1, R2.1, R3.1, R4.1, U1.1 (IN), U1.3 (EN), VIO0.3 |
| 3V | 3V | — |
| D4 | CARDCS_5V | R8.1, U3.5 (2A) |
| GND | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT) and 19 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT) and 19 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT) and 19 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT) and 19 more in the pin evidence |
| D2 | N$8 | ICSP_SI1.2 |
| D3 | BACKLITE | PIN3.2 |
| D11 | N$15 | SJ1.1 |
| D12 | N$14 | SJ2.1 |
| D13 | N$13 | SJ3.1 |
| MISO | N$11 | ICSP_SO0.2 |
| MOSI | N$6 | ICSP_SI0.2 |
| SCK | N$12 | ICSP_CLK0.2 |
| RESET | RESET | D1.C, SW2.1 (P) |
| SCL | SCL | Q2.3 (D), R12.1 |
| SDA | SDA | Q3.3 (D), R11.1 |
| D10 | TFT_CS_5V | R10.1, U3.9 (4A) |
| D9 | TFT_DC_5V | U3.7 (3A) |
| IOREF | VDDIO | R8.2, R9.2, R10.2, R11.2, R12.2, VIO0.2 |
| VIN | VIN | — |
| 5V_ICSP | unconnected-(ARD0-5V-Pad5V_ICSP) | — |
| A4 | unconnected-(ARD0-A4/SDA-PadA4) | — |
| A5 | unconnected-(ARD0-A5/SCL-PadA5) | — |
| A0 | unconnected-(ARD0-PadA0) | — |
| A1 | unconnected-(ARD0-PadA1) | — |
| A2 | unconnected-(ARD0-PadA2) | — |
| A3 | unconnected-(ARD0-PadA3) | — |
| AREF | unconnected-(ARD0-PadAREF) | — |
| D0 | unconnected-(ARD0-PadD0) | — |
| D1 | unconnected-(ARD0-PadD1) | — |
| D5 | unconnected-(ARD0-PadD5) | — |
| D6 | unconnected-(ARD0-PadD6) | — |
| D7 | unconnected-(ARD0-PadD7) | — |
| D8 | unconnected-(ARD0-PadD8) | — |
| RESERVED | unconnected-(ARD0-PadRESERVED) | — |
| RESET_ICSP | unconnected-(ARD0-RST-PadRESET_ICSP) | — |
