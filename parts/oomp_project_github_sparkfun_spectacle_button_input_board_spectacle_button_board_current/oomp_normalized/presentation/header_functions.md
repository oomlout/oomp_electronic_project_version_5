# Spectacle Button Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Button input 0

Connect a switch between IN_0 and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_0 | D6.2, J9.P2 (2), J9.P4 (2), U1.2 (P2.0) |

## J2 · Button input 1

Connect a switch between IN_1 and ground.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_1 | D6.1, J10.P2 (2), J10.P4 (2), U1.3 (P2.1) |

## J3 · Button input 2

Connect a switch between IN_2 and ground.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_2 | D8.2, J11.P2 (2), J11.P4 (2), U1.4 (P2.2) |

## J4 · Button input 3

Connect a switch between IN_3 and ground.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_3 | D8.1, J12.P2 (2), J12.P4 (2), U1.5 (P2.3) |

## J5 · Button input 4

Connect a switch between IN_4 and ground.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_4 | D7.2, J13.P2 (2), J13.P4 (2), U1.6 (P2.5) |

## J6 · Button input 5

Connect a switch between IN_5 and ground.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_5 | D7.1, J14.P2 (2), J14.P4 (2), U1.7 (P2.6) |

## J7 · Button input 6

Connect a switch between IN_6 and ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_6 | D9.2, J15.P2 (2), J15.P4 (2), U1.8 (P2.7) |

## J8 · Button input 7

Connect a switch between IN_7 and ground.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 2 | IN_7 | D9.1, J16.P2 (2), J16.P4 (2), U1.9 (P3.0) |

## J18 · SWD programming

SWD_CLK and SWD_DATA provide debug access alongside XRES, 3.3V and GND.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, JP1.2, R1.2, R5.2, U1.27 (VDD), U2.5 (OUT) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 40 more in the pin evidence |
| 4 | SWD_CLK | U1.12 (P3.3) |
| 5 | SWD_DATA | U1.11 (P3.2) |
| 3 | XRES | R1.1, SW1.4, U1.24 (XRES) |

## J21 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO · connects to U1 CY8C4146LQI-S422

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 39 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D2.C, D3.C, D4.3, D5.3 and 39 more in the pin evidence |
| 4 | RXI | U1.21 (P0.4) |
| 5 | TXO | U1.22 (P0.5) |
| 3 | unconnected-(J21-Pad3) | — |
| 6 | unconnected-(J21-Pad6) | — |
