# Gram Piano · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP9 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, JP3.3, RX-I, TX-O · connects to U3 ATMEGA328P_PDIP_EZ / C2 0.1uF

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.1 |
| 5 | GND | BAT2.GND@1 (-), C1.1, C3.1, C10.2, J1.6, R10.P$1 (1), R11.1 (CCW), R12.P$1 (1), S2.3, S2.4, SP1.-, U3.22 (GND) and 1 more in the pin evidence |
| 6 | GND | BAT2.GND@1 (-), C1.1, C3.1, C10.2, J1.6, R10.P$1 (1), R11.1 (CCW), R12.P$1 (1), S2.3, S2.4, SP1.-, U3.22 (GND) and 1 more in the pin evidence |
| 4 | JP3.3 | JP1.2 |
| 3 | RX-I | U3.2 (PD0(RXD)) |
| 2 | TX-O | U3.3 (PD1(TXD)) |
