# OBD II UART · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP9 · NVM reset

DNP contacts expose RST_NVM and ground. Check IC1 and the R5 indicator branch.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.C (-), C5.2, C7.2, IC1.16 (VSS), IC1.24 (AVSS), IC1.5 (VSS), IC1.EXP (PAD), R6.1, C6.2 and 30 more in the pin evidence |
| 1 | RST_NVM | IC1.18 (~{OBD_TX_LED}/~{RST_NVM}), R5.2 |

## JP1 · Vehicle bus access

CAN_HI and CAN_LO share IC4 and X2. J1850 and K/L lines also join X2. Check VBAT downstream of D4.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | CAN_HI | X2.3, IC4.7 (CANH), R14.2 |
| 7 | CAN_LO | X2.5, IC4.6 (CANL), R15.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.C (-), C5.2, C7.2, IC1.16 (VSS), IC1.24 (AVSS), IC1.5 (VSS), IC1.EXP (PAD), R6.1, C6.2 and 30 more in the pin evidence |
| 3 | J1850BUS+ | X2.7, D1.1 (C), R21.1, R28.1, R30.1 |
| 2 | J1850BUS- | X2.6, Q8.3 (C), R29.1, R31.2 |
| 5 | K-LINE | X2.4, Q4.3 (C), R11.2, R12.1 |
| 4 | L-LINE | X2.8, Q3.3 (C), R8.2 |
| 8 | VBAT | D4.C, IC3.3 (VCC), R8.1, R10.1, R11.1, C14.1, U2.3 (IN) |

## JP8 · Host serial

DNP row. RX-I and TX-O reach IC1. TX-O has a 5V pull-up at R25. NC1 to NC3 do not establish serial controls.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| GND | GND | C1.2, C2.2, C3.2, C4.C (-), C5.2, C7.2, IC1.16 (VSS), IC1.24 (AVSS), IC1.5 (VSS), IC1.EXP (PAD), R6.1, C6.2 and 30 more in the pin evidence |
| DTR | NC1 | — |
| VCC | NC2 | — |
| CTS | NC3 | — |
| TXO | RX-I | IC1.13 (UART_RX) |
| RXI | TX-O | IC1.14 (UART_TX), R25.2 |
