# FTDI Basic 3.3 V · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes CTS, DTR, GND, POWER, RXI, TXO · connects to U1 FT232RLSSOP

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | U1.11 (CTS) |
| 6 | DTR | U1.2 (DTR) |
| 1 | GND | C1.2, C2.2, C5.C (-), U1.18 (GND18), U1.21 (GND21), U1.25 (AGND), U1.26 (TEST), U1.7 (GND7), X2.GND |
| 3 | POWER | SJ2.2, U1.4 (VCCIO) |
| 5 | RXI | U1.5 (RXD) |
| 4 | TXO | U1.1 (TXD) |
