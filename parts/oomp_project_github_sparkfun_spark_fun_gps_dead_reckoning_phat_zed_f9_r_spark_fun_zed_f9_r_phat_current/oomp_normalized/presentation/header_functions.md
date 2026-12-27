# Spark Fun ZED F9 R Phat · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Second UART

GND to U1. RXI2 to R6. TXO2 to R6.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 94 more in the pin evidence |
| 4 | RXI2 | R6.P7 (2) |
| 5 | TXO2 | R6.P8 (2) |
| 2 | unconnected-(J3-Pad2) | — |
| 3 | unconnected-(J3-Pad3) | — |
| 6 | unconnected-(J3-Pad6) | — |

## J4 · Timing and control

DIR+ to R20. GND to U1. INT to R3. PPS to D2. WT+ to R19. ~{RESET} to R3. ~{SAFEBOOT} to R3.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | DIR+ | R20.1 |
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 93 more in the pin evidence |
| 8 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 93 more in the pin evidence |
| 3 | INT | R3.P3 (1) |
| 4 | PPS | D2.A, R3.P4 (1) |
| 5 | WT+ | R19.1 |
| 1 | ~{RESET} | R3.P1 (1) |
| 2 | ~{SAFEBOOT} | R3.P2 (1) |

## J6 · Pi host

RXI and TXO share SPI data. Check CLK, CS and the Qwiic pair separately. Duplicate lands share signals.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C4.1, C7.1, C8.1, C10.1, D1.A, D3.A, D5.A, J5.2, JP6.2, R1.2 and 9 more in the pin evidence |
| 17 | 3.3V | C1.1, C2.1, C4.1, C7.1, C8.1, C10.1, D1.A, D3.A, D5.A, J5.2, JP6.2, R1.2 and 9 more in the pin evidence |
| 17B | 3.3V | C1.1, C2.1, C4.1, C7.1, C8.1, C10.1, D1.A, D3.A, D5.A, J5.2, JP6.2, R1.2 and 9 more in the pin evidence |
| 1B | 3.3V | C1.1, C2.1, C4.1, C7.1, C8.1, C10.1, D1.A, D3.A, D5.A, J5.2, JP6.2, R1.2 and 9 more in the pin evidence |
| 26 | CE1 | — |
| 26B | CE1 | — |
| 14 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 14B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 20 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 20B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 25 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 25B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 30 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 30B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 34 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 34B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 39 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 39B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 6B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 9B | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D6.2 and 79 more in the pin evidence |
| 7 | GP4 | — |
| 7B | GP4 | — |
| 31 | GP6 | — |
| 31B | GP6 | — |
| 32 | GP12 | — |
| 32B | GP12 | — |
| 33 | GP13 | — |
| 33B | GP13 | — |
| 36 | GP16 | — |
| 36B | GP16 | — |
| 11 | GP17 | — |
| 11B | GP17 | — |
| 12 | GP18 | — |
| 12B | GP18 | — |
| 35 | GP19 | — |
| 35B | GP19 | — |
| 38 | GP20 | — |
| 38B | GP20 | — |
| 40 | GP21 | — |
| 40B | GP21 | — |
| 15 | GP22 | — |
| 15B | GP22 | — |
| 16 | GP23 | — |
| 16B | GP23 | — |
| 18 | GP24 | — |
| 18B | GP24 | — |
| 22 | GP25 | — |
| 22B | GP25 | — |
| 37 | GP26 | — |
| 37B | GP26 | — |
| 13 | GP27 | — |
| 13B | GP27 | — |
| 28 | ID_SC | — |
| 28B | ID_SC | — |
| 27 | ID_SD | — |
| 27B | ID_SD | — |
| 2 | Net-(J6-5V-Pad2) | — |
| 2B | Net-(J6-5V-Pad2) | — |
| 4 | Net-(J6-5V-Pad2) | — |
| 4B | Net-(J6-5V-Pad2) | — |
| 5 | QWIIC_SCL | J5.4, R8.1 |
| 5B | QWIIC_SCL | J5.4, R8.1 |
| 3 | QWIIC_SDA | J5.3, R13.1 |
| 3B | QWIIC_SDA | J5.3, R13.1 |
| 19 | RXI/CIPO | R5.P2 (1), TP1.P$1 (1) |
| 19B | RXI/CIPO | R5.P2 (1), TP1.P$1 (1) |
| 8 | RXI/CIPO | R5.P2 (1), TP1.P$1 (1) |
| 8B | RXI/CIPO | R5.P2 (1), TP1.P$1 (1) |
| 23 | SCL/CLK | R5.P4 (1), TP3.P$1 (1) |
| 23B | SCL/CLK | R5.P4 (1), TP3.P$1 (1) |
| 24 | SDA/~{CS} | R5.P3 (1), TP4.P$1 (1) |
| 24B | SDA/~{CS} | R5.P3 (1), TP4.P$1 (1) |
| 10 | TXO/COPI | R5.P1 (1), TP2.P$1 (1) |
| 10B | TXO/COPI | R5.P1 (1), TP2.P$1 (1) |
| 21 | TXO/COPI | R5.P1 (1), TP2.P$1 (1) |
| 21B | TXO/COPI | R5.P1 (1), TP2.P$1 (1) |
| 29 | TX_READY | R4.2 |
| 29B | TX_READY | R4.2 |
