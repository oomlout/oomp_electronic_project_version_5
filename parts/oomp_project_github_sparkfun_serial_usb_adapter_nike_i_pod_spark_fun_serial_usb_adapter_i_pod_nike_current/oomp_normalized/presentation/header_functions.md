# Spark Fun Serial USB Adapter i Pod Nike · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, TXD, USB-RX · connects to U$2 IPOD_CONNECTOR_FEMALE / U1 FT232RL-BASICSSOP

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C11.1, U$2.18 (3.3V), U1.17 (3V3OUT) |
| 2 | GND | C5.C (-), C11.2, C14.2, POWER0.C, U$2.1 (GND), U$2.11 (GND), U$2.15 (GND), U$2.16 (GND), U$2.29 (GND), U$2.30 (GND), U1.18 (GND2), U1.21 (GND3) and 4 more in the pin evidence |
| 3 | TXD | SJ1.2, U$2.12 (TX) |
| 4 | USB-RX | U$2.13 (RX), U1.5 (RXD) |
