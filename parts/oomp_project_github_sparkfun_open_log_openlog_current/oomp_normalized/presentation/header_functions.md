# OpenLog · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, RAW, RXI, TXO · connects to U1 ATMEGA328P_TQFP / C2 0.1uF

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | DTR | C2.2 |
| 1 | GND | C1.K (-), C3.1, C4.2, D1.C, D3.C, Q1.2, U1.21 (AGND), U1.3 (GND), U1.5 (GND), U2.2 (GND), U3.6 (GND), U3.GND1 (SHIELD) and 1 more in the pin evidence |
| 2 | GND | C1.K (-), C3.1, C4.2, D1.C, D3.C, Q1.2, U1.21 (AGND), U1.3 (GND), U1.5 (GND), U2.2 (GND), U3.6 (GND), U3.GND1 (SHIELD) and 1 more in the pin evidence |
| 3 | RAW | U2.1 (IN), U2.3 (EN) |
| 5 | RXI | U1.30 (PD0(RXD)) |
| 4 | TXO | U1.31 (PD1(TXD)) |
