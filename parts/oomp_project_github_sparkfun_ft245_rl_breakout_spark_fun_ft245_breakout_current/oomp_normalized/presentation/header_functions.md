# Spark Fun FT245 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · FT245 data bus

D0 through D7 expose eight parallel data pins alongside VCCIO.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D0 | U1.1 (D0) |
| 3 | D1 | U1.5 (D1) |
| 4 | D2 | U1.3 (D2) |
| 5 | D3 | U1.11 (D3) |
| 6 | D4 | U1.2 (D4) |
| 7 | D5 | U1.9 (D5) |
| 8 | D6 | U1.10 (D6) |
| 9 | D7 | U1.6 (D7) |
| 1 | VCCIO | SJ1.2, U1.4 (VCCIO) |

## JP2 · FT245 FIFO controls

RD, WR, RXF and TXE expose read, write and FIFO status alongside PWEN and the power rails.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, SJ1.1, U1.17 (3V3OUT) |
| 8 | GND | C1.C (-), C2.2, C3.2, U1.18 (GND2), U1.21 (GND3), U1.25 (AGND), U1.26 (TEST), U1.7 (GND1), X2.GND |
| 9 | GND | C1.C (-), C2.2, C3.2, U1.18 (GND2), U1.21 (GND3), U1.25 (AGND), U1.26 (TEST), U1.7 (GND1), X2.GND |
| 7 | PWEN | U1.12 (PWEN) |
| 6 | RD | U1.13 (RD) |
| 4 | RXF | U1.23 (RXF) |
| 3 | TXE | U1.22 (TXE) |
| 1 | VUSB | C1.A (+), C2.1, U1.20 (VCC), X2.VBUS |
| 5 | WR | U1.14 (WR) |
