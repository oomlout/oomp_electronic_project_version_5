# Spark Fun ESP8266 Wi Fi Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Arduino radio serial

Hardware and software serial pairs share the rows with ARD_RST, 5 V and ground.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | 5V | C2.1, R9.2, R13.2, SJ3.1, U1.1 (IN), U1.3 (EN) |
| RX | ARD_HW_RX | S1.4 |
| TX | ARD_HW_TX | S1.1 |
| RES | ARD_RST | S2.3 (2), SJ4.1 |
| D8 | ARD_SW_RX | S1.6 |
| D9 | ARD_SW_TX | S1.3 |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C9.2, E1.GND, E1.GND2 (GND), JP2.GND (6), JP4.P$1 (GND), JP4.P$2 (GND) and 11 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C9.2, E1.GND, E1.GND2 (GND), JP2.GND (6), JP4.P$1 (GND), JP4.P$2 (GND) and 11 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C9.2, E1.GND, E1.GND2 (GND), JP2.GND (6), JP4.P$1 (GND), JP4.P$2 (GND) and 11 more in the pin evidence |
| D3 | unconnected-(JP3-*D3-PadD3) | — |
| D5 | unconnected-(JP3-*D5-PadD5) | — |
| D6 | unconnected-(JP3-*D6-PadD6) | — |
| D10 | unconnected-(JP3-*D10-PadD10) | — |
| D11 | unconnected-(JP3-*D11-PadD11) | — |
| 3.3V | unconnected-(JP3-Pad3.3V) | — |
| A0 | unconnected-(JP3-PadA0) | — |
| A1 | unconnected-(JP3-PadA1) | — |
| A2 | unconnected-(JP3-PadA2) | — |
| A3 | unconnected-(JP3-PadA3) | — |
| A4 | unconnected-(JP3-PadA4) | — |
| A5 | unconnected-(JP3-PadA5) | — |
| AREF | unconnected-(JP3-PadAREF) | — |
| D2 | unconnected-(JP3-PadD2) | — |
| D4 | unconnected-(JP3-PadD4) | — |
| D7 | unconnected-(JP3-PadD7) | — |
| D12 | unconnected-(JP3-PadD12) | — |
| D13 | unconnected-(JP3-PadD13) | — |
| IOREF | unconnected-(JP3-PadIOREF) | — |
| SCL | unconnected-(JP3-PadSCL) | — |
| SDA | unconnected-(JP3-PadSDA) | — |
| VIN | unconnected-(JP3-PadVIN) | — |

## JP1 · ESP8266 contacts

GPIO, ADC, XPD and reset reach U2.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | ADC | U2.6 (TOUT/ADC) |
| 11 | GPIO0 | D3.A, R14.1, U2.15 (SPICS2/GPIO0) |
| 5 | GPIO2 | U2.14 (GPIO2) |
| 4 | GPIO4 | SJ4.2, U2.16 (GPIO4) |
| 1 | GPIO5 | R6.1, U2.24 (GPIO5) |
| 7 | GPIO12 | U2.10 (MTDI/SPIQ/GPIO12) |
| 6 | GPIO13 | U2.12 (MTCK/SPID/GPIO13) |
| 8 | GPIO14 | U2.9 (MTMS/SPICLK/GPIO14) |
| 3 | GPIO15 | R8.2, U2.13 (MTDO/SPICS/GPIO15) |
| 2 | RESET | C7.1, R5.1, TP7.P$1 (1), U2.32 (EXT_RSTB) |
| 9 | XPD | U2.8 (XPD_DCDC/GPIO16) |

## JP2 · FTDI serial access

RX_HIGH, TX_HIGH, DTR and ground reach this serial row.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| DTR | DTR | C7.2, SJ1.1, SJ2.1 |
| GND | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C9.2, E1.GND, E1.GND2 (GND), JP3.GND@0 (GND), JP3.GND@1 (GND), JP3.GND@2 (GND) and 13 more in the pin evidence |
| VCC | Net-(JP2-4) | SJ3.2 |
| TXO | RX_HIGH | Q1.3 (D), R9.1, S1.2 |
| RXI | TX_HIGH | Q2.3 (D), R13.1, S1.5 |
| CTS | unconnected-(JP2-5-PadCTS) | — |
