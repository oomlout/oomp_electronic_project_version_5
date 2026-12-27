# Spark Fun Main Board Single · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J13 · Processor reset

~{RESET} to J1.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RESET} | J1.6 (~{RESET}), J5.10 (~{RESET}), J6.68 (DFU_~{RST}), S1.3 (2), S1.4 (2) |

## J9 · Ground contact

GND to U1.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C11.2, C12.2, D1.A, DIVIDER0.1, H2.1 and 53 more in the pin evidence |

## J12 · Battery supply

GND to U1. V_BATT to U2.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C11.2, C12.2, D1.A, DIVIDER0.1, H2.1 and 53 more in the pin evidence |
| 2 | V_BATT | C4.1, J8.2 (+), Q1.3 (D), TP3.1, U2.3 (VBAT) |

## J7 · Serial selection

RX1/2S2 and TX1/1S2 share U1. Check SEL before using the pair.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C11.2, C12.2, D1.A, DIVIDER0.1, H2.1 and 53 more in the pin evidence |
| 2 | RX1/2S2 | U1.P8 (2S2) |
| 1 | TX1/1S2 | U1.P2 (1S2) |
| 3 | ~{SEL}/2IN | R12.1, U1.P10 (2IN) |

## J5 · SWD debug

SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | I2C_PU0.2, J1.2 (3.3V), J1.74 (3.3V), J6.73 (3.3V), Q2.2 (S), R11.2, R12.2, R13.1, TP2.1, U1.P11 (VCC), UNK3V3_MEAS0.2, UNK3V3_MEAS0.4 (2) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C11.2, C12.2, D1.A, DIVIDER0.1, H2.1 and 51 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C11.2, C12.2, D1.A, DIVIDER0.1, H2.1 and 51 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C11.2, C12.2, D1.A, DIVIDER0.1, H2.1 and 51 more in the pin evidence |
| 4 | SWDCK | J1.21 (SWDCK) |
| 2 | SWDIO | J1.23 (SWDIO), TP1.1 |
| 6 | unconnected-(J5-SWO-Pad6) | — |
| 10 | ~{RESET} | J1.6 (~{RESET}), J6.68 (DFU_~{RST}), J13.1, S1.3 (2), S1.4 (2) |
