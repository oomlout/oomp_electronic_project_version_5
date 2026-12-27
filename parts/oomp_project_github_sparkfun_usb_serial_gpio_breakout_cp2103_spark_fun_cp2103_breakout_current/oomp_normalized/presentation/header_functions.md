# Spark Fun CP2103 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Unassigned lands

No connected signal assigned in the available CAD

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP1-Pad1) | — |
| 2 | unconnected-(JP1-Pad2) | — |

## JP2 · Unassigned lands

No connected signal assigned in the available CAD

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP2-Pad1) | — |
| 2 | unconnected-(JP2-Pad2) | — |

## JP3 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RX, TX · connects to U1 CP2103

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.A (+), U1.5 (VIO), U1.6 (VDD) |
| 4 | GND | C1.2, C2.2, C3.C (-), LED1.C, U1.2 (GND), U1.EXP (GND), U1.M (GND), X1.GND |
| 3 | RX | U1.24 (RXD) |
| 2 | TX | U1.25 (TXD) |

## JP5 · Digital I/O

Connect external digital inputs or outputs · Exposes GPIO0, GPIO1, GPIO2, GPIO3 · connects to U1 CP2103

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GPIO0 | U1.19 (GPIO_0) |
| 3 | GPIO1 | U1.18 (GPIO_1) |
| 2 | GPIO2 | U1.17 (GPIO_2) |
| 1 | GPIO3 | U1.16 (GPIO_3) |

## JP4 · Control and status

Use the control or status pins · Exposes CTS, DCD, DSR, DTR, RI, RST, RTS and more · connects to U1 CP2103

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CTS | U1.22 (CTS) |
| 7 | DCD | U1.28 (DCD) |
| 3 | DSR | U1.26 (DSR) |
| 2 | DTR | U1.27 (DTR) |
| 6 | RI | U1.1 (RI) |
| 10 | RST | U1.9 (~{RST}) |
| 4 | RTS | U1.23 (RTS) |
| 8 | SUSP1 | U1.12 (SUSPEND) |
| 9 | SUSP2 | U1.11 (~{SUSPEND}) |
| 1 | VCC | C1.1, R1.2, U1.7 (REGIN), U1.8 (VBUS), X1.VBUS |
