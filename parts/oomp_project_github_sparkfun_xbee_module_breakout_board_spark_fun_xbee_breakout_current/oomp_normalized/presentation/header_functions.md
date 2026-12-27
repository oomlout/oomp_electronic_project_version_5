# Spark Fun XBee Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Control and status

Use the control or status pins · See pad mapping · connects to U1 XBEE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | Net-(JP1-Pad8) | U1.8 (RES) |
| 3 | Net-(U1-DIN) | U1.3 (DIN) |
| 7 | Net-(U1-DIO11) | U1.7 (DIO11) |
| 4 | Net-(U1-DIO12) | U1.4 (DIO12) |
| 2 | Net-(U1-DOUT) | U1.2 (DOUT) |
| 9 | Net-(U1-DTR) | U1.9 (DTR) |
| 10 | Net-(U1-GND) | U1.10 (GND) |
| 5 | Net-(U1-RESET) | U1.5 (RESET) |
| 6 | Net-(U1-RSSI) | U1.6 (RSSI) |
| 1 | Net-(U1-VDD) | U1.1 (VDD) |

## JP2 · Pin adapter

Adapt between contact patterns · See pad mapping · connects to U1 XBEE

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | Net-(JP2-Pad7) | U1.14 (RES) |
| 9 | Net-(U1-CTS) | U1.12 (CTS) |
| 1 | Net-(U1-DIO0) | U1.20 (DIO0) |
| 2 | Net-(U1-DIO1) | U1.19 (DIO1) |
| 3 | Net-(U1-DIO2) | U1.18 (DIO2) |
| 4 | Net-(U1-DIO3) | U1.17 (DIO3) |
| 10 | Net-(U1-DIO4) | U1.11 (DIO4) |
| 6 | Net-(U1-DIO5) | U1.15 (DIO5) |
| 8 | Net-(U1-DIO9) | U1.13 (DIO9) |
| 5 | Net-(U1-RTS) | U1.16 (RTS) |
