# Mr Roboto · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm IC1 NCP1402 value against NCP1400 library device before reuse.

## JP9 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, RX-I, TX-O, VCC · connects to U1 ATmega328 / C2 0.1uF

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.1 |
| 5 | GND | C1.1, C3.1, C4.C (-), C5.C (-), C10.2, IC1.4 (GND), JP3.1, R1.P$1 (1), R3.P$1 (1), R4.1 (CCW), R6.1, SG1.+ (1) and 12 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C4.C (-), C5.C (-), C10.2, IC1.4 (GND), JP3.1, R1.P$1 (1), R3.P$1 (1), R4.1 (CCW), R6.1, SG1.+ (1) and 12 more in the pin evidence |
| 3 | RX-I | U1.30 (PD0(RXD)) |
| 2 | TX-O | U1.31 (PD1(TXD)) |
| 4 | VCC | C3.2, C5.A (+), C10.1, D1.C, IC1.1 (EN), IC1.2 (OUT), Q1.3 (C), R2.2, R4.3 (CW), R5.1 (P$1), U1.18 (AVCC), U1.4 (VCC) and 3 more in the pin evidence |
