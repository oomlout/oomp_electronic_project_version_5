# SparkFun 9DoF IMU Breakout - IM19 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Triple UART

RXD1 to RXD3 and TXD1 to TXD3 reach U2. Check CH342_EN before using the first two pairs.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C1.1, C2.1, C3.1, C4.1, C6.1, C10.1, C12.1, C13.1, D5.5 (K4), J4.8 (Pin_8), PWR.1.2 (B), R2.2 and 6 more in the pin evidence |
| 8 | 5V | C8.1, C9.1, JP1.2 (B), R1.2, U3.1 (VIN), VCC.1.3 (C) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 22 more in the pin evidence |
| 2 | RXD1 | D4.4 (K3), U2.17 (UART1_RX), U4.2 (1Z) |
| 4 | RXD2 | D4.1 (K1), U2.8 (UART2_RX), U4.9 (3Z) |
| 6 | RXD3 | D5.4 (K3), R3.1, U2.13 (NC) |
| 1 | TXD1 | D4.3 (K2), U2.16 (UART1_TX), U4.3 (2Z) |
| 3 | TXD2 | D4.5 (K4), U2.7 (UART2_TX), U4.10 (4Z) |
| 5 | TXD3 | D5.3 (K2), J1.2 (Pin_2), U2.14 (NC) |

## J4 · Control and PPS

Boot, PPS, GPIO and reset reach U2. CH342_EN controls U4. Confirm 3V3_EN before applying VIN.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, C2.1, C3.1, C4.1, C6.1, C10.1, C12.1, C13.1, D5.5 (K4), J2.7 (Pin_7), PWR.1.2 (B), R2.2 and 6 more in the pin evidence |
| 1 | 3V3_EN | R1.1, U3.3 (EN) |
| 4 | BOOT | D7.4 (K3), U2.1 (BOOT) |
| 6 | CH342_EN | CH342_EN.1.2 (B), R2.1, U4.12 (4E), U4.13 (1E), U4.5 (2E), U4.6 (3E) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 22 more in the pin evidence |
| 5 | GPIO | D7.3 (K2), U2.5 (GPIO) |
| 3 | PPS | D7.5 (K4), U2.15 (1PPS) |
| 7 | VIN | D2.2 (A) |
| 2 | ~{RESET} | D7.1 (K1), U2.2 (~{RST}) |
