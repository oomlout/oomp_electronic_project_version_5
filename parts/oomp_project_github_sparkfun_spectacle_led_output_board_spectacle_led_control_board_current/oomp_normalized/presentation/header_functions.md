# Spectacle LED Control Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · SWD debug

SWD_CLK and SWD_DATA reach U1 with XRES and supply contacts.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, JP1.2, R1.2, R5.2, U1.32 (VDDD), U1.33 (VDDA), U2.5 (OUT) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 16 more in the pin evidence |
| 4 | SWD_CLK | U1.13 (P3.3) |
| 5 | SWD_DATA | U1.12 (P3.2) |
| 3 | XRES | R1.1, SW1.1, U1.30 (XRES) |

## J9 · Serial access

RXI and TXO accompany ground.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 15 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 15 more in the pin evidence |
| 4 | RXI | U1.26 (P0.4) |
| 5 | TXO | U1.27 (P0.5) |
| 3 | unconnected-(J9-Pad3) | — |
| 6 | unconnected-(J9-Pad6) | — |
