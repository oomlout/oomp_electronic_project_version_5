# Geiger Counter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 5V, GND, MCU_RX, MCU_TX, OUT, RST · connects to U8 ATMEGA328_SMT / U10 FT232RL-BASICSSOP

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C7.1, C10.A (+), C11.2, LED2.A, R11.2, R12.2, S1.C@1 (2), U8.18 (AVCC), U8.20 (AREF), U8.4 (VCC), U8.6 (VCC), U10.20 (VCC) and 3 more in the pin evidence |
| 2 | GND | C2.C (-), C4.2, C6.2, C10.C (-), C11.1, LED1.C, Q1.2 (E), R4.1, R6.P$2 (2), R14.P$2 (2), R17.P$1 (1), S2.1 and 11 more in the pin evidence |
| 5 | MCU_RX | U8.30 (PD0(RXD)), U10.1 (TXD) |
| 4 | MCU_TX | U8.31 (PD1(TXD)), U10.5 (RXD) |
| 3 | OUT | Q2.1 (E), R17.P$2 (2), U8.32 (PD2(INT0)) |
| 6 | RST | C3.1, R11.1, S2.3, S2.4, U8.29 (PC6(/RESET)), U17.5 |
