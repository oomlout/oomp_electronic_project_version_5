# SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Receiver UART

HV-RX2 and TX2 use distinct paths. Check JP4 for VOUT and confirm permissible levels.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C3.2, C5.2, C7.2, C8.2, C13.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D4.1 (K), D8.2 (A) and 71 more in the pin evidence |
| 3 | HV-RX2 | J8.3 (Pin_3), R8.1 |
| 2 | TX2 | D10.3 (K2), J6.8 (Pin_8), J8.2 (Pin_2), U3.25 (TXD2) |
| 4 | VOUT | J8.1 (Pin_1), JP4.2 (B) |
| 1 | unconnected-(J2-Pin_1-Pad1) | — |
| 5 | unconnected-(J2-Pin_5-Pad5) | — |

## J4 · Timing and control

3.3V to U2. EVENTA to U3. EVENTB to U3. GND to U1. GPIO1 to U3. GPIO2 to U3. PPS1 to U3. PPS2 to U3. ~{RESET} to U3.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C5.1, C8.1, C14.1, J6.2 (Pin_2), JP2.2 (B), JP4.1 (A), L1.1, U2.5 (VOUT), U3.44 (VDD_3V3), U3.45 (VDD_3V3) |
| 3 | EVENTA | D8.3 (K2), U3.39 (EVENTA) |
| 4 | EVENTB | D8.4 (K3), U3.40 (EVENTB) |
| 1 | GND | C1.2, C3.2, C5.2, C7.2, C8.2, C13.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D4.1 (K), D8.2 (A) and 70 more in the pin evidence |
| 10 | GND | C1.2, C3.2, C5.2, C7.2, C8.2, C13.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D4.1 (K), D8.2 (A) and 70 more in the pin evidence |
| 7 | GPIO1 | D12.3 (K2), JP8.2 (B), U3.52 (GPIO1) |
| 8 | GPIO2 | D12.4 (K3), JP5.2 (B), U3.53 (GPIO2) |
| 5 | PPS1 | D8.5 (K4), JP3.2 (B), U3.42 (PPS1) |
| 6 | PPS2 | D8.1 (K1), U3.43 (PPS2) |
| 9 | ~{RESET} | D12.5 (K4), U3.7 (~{RST_IN}) |

## J6 · Dual UART

RX1/TX1 and RX2/TX2 reach U3. RTS2 and CTS2 support flow control. Check 3V3_EN.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C5.1, C8.1, C14.1, J4.2 (Pin_2), JP2.2 (B), JP4.1 (A), L1.1, U2.5 (VOUT), U3.44 (VDD_3V3), U3.45 (VDD_3V3) |
| 4 | 3V3_EN | D13.3 (K2), R9.1, U2.3 (EN) |
| 6 | CTS2 | D13.5 (K4), U3.28 (CTS2) |
| 1 | GND | C1.2, C3.2, C5.2, C7.2, C8.2, C13.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D4.1 (K), D8.2 (A) and 70 more in the pin evidence |
| 11 | GND | C1.2, C3.2, C5.2, C7.2, C8.2, C13.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D4.1 (K), D8.2 (A) and 70 more in the pin evidence |
| 7 | RTS2 | D10.4 (K3), U3.26 (RTS2) |
| 10 | RX1 | D10.5 (K4), U3.9 (RXD1) |
| 5 | RX2 | D13.1 (K1), R8.2, U3.29 (RXD2) |
| 9 | TX1 | D10.1 (K1), U3.10 (TXD1) |
| 8 | TX2 | D10.3 (K2), J2.2 (Pin_2), J8.2 (Pin_2), U3.25 (TXD2) |
| 3 | VIN | D7.2 (A) |
