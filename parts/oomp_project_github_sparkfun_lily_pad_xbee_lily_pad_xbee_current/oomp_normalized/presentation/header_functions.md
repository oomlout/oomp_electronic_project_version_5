# Lily Pad XBee · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RX-I, TX-O · connects to U1 XBEE-1B3 / U$45 SEWTAP9

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C2.A (+), C3.1, SJ2.1, U$47.1, U1.1 (VDD), U2.5 (OUT) |
| 6 | GND | C1.2, C2.C (-), C3.2, C4.2, S1.1, S1.2, SJ1.1, U$36.1, U$46.1, U1.10 (GND), U2.2 (GND) |
| 3 | RX-I | U$45.1, U1.3 (DIN) |
| 2 | TX-O | U$44.1, U1.2 (DOUT) |
| 5 | unconnected-(JP1-CTS-Pad5) | — |
| 1 | unconnected-(JP1-DTR-Pad1) | — |
