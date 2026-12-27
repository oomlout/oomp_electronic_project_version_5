# Spark Fun RF Transceiver RFM22 B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Antenna feed

Exposes ANT · connects to RFM22-XXX-S2 RFM22

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/antenna`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | RFM22-XXX-S2.1 (ANT) |

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes GPIO2, GPIO_0, GPIO_1 · connects to RFM22-XXX-S2 RFM22

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO2 | RFM22-XXX-S2.8 (GPIO_2) |
| 3 | GPIO_0 | RFM22-XXX-S2.6 (GPIO_0) |
| 2 | GPIO_1 | RFM22-XXX-S2.7 (GPIO_1) |

## JP0 · Power rails

Exposes 3.3V, GND

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | RFM22-XXX-S2.5 (VCC) |
| 1 | GND | RFM22-XXX-S2.15 (SDN), RFM22-XXX-S2.16 (GND), RFM22-XXX-S2.2 (GND), RFM22-XXX-S2.9 (GND) |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes RX_ANT, TX_ANT · connects to RFM22-XXX-S2 RFM22

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RX_ANT | RFM22-XXX-S2.3 (RX_ANT) |
| 2 | TX_ANT | RFM22-XXX-S2.4 (TX_ANT) |

## JP4 · SPI access

Access the synchronous serial bus · Exposes NIRQ, NSEL, SCLK, SDI, SDO · connects to RFM22-XXX-S2 RFM22

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | NIRQ | RFM22-XXX-S2.14 (NIRQ) |
| 2 | NSEL | RFM22-XXX-S2.13 (NSEL) |
| 3 | SCLK | RFM22-XXX-S2.12 (SCLK) |
| 4 | SDI | RFM22-XXX-S2.11 (SDI) |
| 5 | SDO | RFM22-XXX-S2.10 (SDO) |
