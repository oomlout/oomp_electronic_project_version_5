# Copernicus DIP Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · GPS receiver control

Access LNA, OPEN, SHORT, R1, R2, XRST and XSTBY beside VBAT, VCC and ground.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | GND | C1.2, C3.2, JP3.GND@0 (GND), JP3.GND@1 (GND), JP3.GND@2 (GND), JP3.GND@3 (GND), U1.1 (GND), U1.13 (GND), U1.14 (GND), U1.15 (GND), U1.2 (GND), U1.27 (GND) and 2 more in the pin evidence |
| 1 | LNA | U1.5 (LNA) |
| 3 | OPEN | U1.7 (OPEN) |
| 5 | R1 | U1.9 (RESERVED1) |
| 6 | R2 | U1.10 (RESERVED2) |
| 4 | SHORT | U1.8 (SHORT) |
| 2 | VBAT | U1.6 (VBAT) |
| 8 | VCC | C1.1, C3.1, L1.1, SJ1.1, U1.12 (VCC) |
| 7 | XRST | U1.11 (XRESET) |
| 10 | XSTBY | SJ1.2, U1.16 (XSTANDBY) |

## JP2 · Clock output

Access the timing signal · Exposes PPS, R3, R4, R5, R6, R7, RX-A and more · connects to U1 COPERNICUS

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | PPS | U1.19 (PPS) |
| 1 | R3 | U1.17 (RESERVED3) |
| 2 | R4 | U1.18 (RESERVED4) |
| 6 | R5 | U1.22 (RESERVED5) |
| 9 | R6 | U1.25 (RESERVED6) |
| 10 | R7 | U1.26 (RESERVED7) |
| 5 | RX-A | U1.21 (RXD-A) |
| 4 | RX-B | U1.20 (RXD-B) |
| 7 | TX-A | U1.23 (TXD-A) |
| 8 | TX-B | U1.24 (TXD-B) |
