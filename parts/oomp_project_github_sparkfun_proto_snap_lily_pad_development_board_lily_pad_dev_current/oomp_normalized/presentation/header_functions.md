# Lily Pad Dev · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm ATMEGA328 value versus ATMEGA168 device at U1 and the breakaway outline.

## JP2 · Serial programming

RXI and TXO reach U1. DTR couples through C4 to RST. Check S1 and FTDI_VCC.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C4.1, TP-DTR0.P$1 (1) |
| 4 | FTDI_VCC | C9.1, D4.A, S1.3 (1), S1.6 (4), TP1.P$1 (1), U4.4 (VIN) |
| 5 | GND | B1.- (2), BUTTON-0.1, C1.2, C2.C (-), C3.2, C5.2, C9.2, C10.2, D1.C, D3.2 (A), JP1.1, LIGHT-0.1 and 33 more in the pin evidence |
| 6 | GND | B1.- (2), BUTTON-0.1, C1.2, C2.C (-), C3.2, C5.2, C9.2, C10.2, D1.C, D3.2 (A), JP1.1, LIGHT-0.1 and 33 more in the pin evidence |
| 3 | RXI | TP-RX0.P$1 (1), U1.30 (PD0(RXD)) |
| 2 | TXO | TP-TX0.P$1 (1), U1.31 (PD1(TXD)) |
