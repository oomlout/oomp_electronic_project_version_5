# Adafruit ESP32 Huzzah Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes 3.3V, GND, GPI34, GPI35, GPIO12, GPIO13, GPIO14 and more · connects to X1 ESP32_WROOM32 / D1 1n4148

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | 3.3V | C1.1, C3.1, C4.1, R4.2, U1.5 (OUT), X1.2 (3.3V) |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D3.C, JP1.6, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), U1.2 (GND) and 5 more in the pin evidence |
| 4 | GPI34 | X1.6 (I34/A1_6) |
| 5 | GPI35 | X1.7 (I35/A1_7) |
| 12 | GPIO12 | X1.14 (IO12/A2_5) |
| 13 | GPIO13 | R2.1, X1.16 (IO13/A2_4) |
| 11 | GPIO14 | X1.13 (IO14/A2_6) |
| 8 | GPIO25 | X1.10 (IO25/DAC1/A2_8) |
| 9 | GPIO26 | X1.11 (IO26/DAC2/A2_9) |
| 10 | GPIO27 | X1.12 (IO27/A2_7) |
| 6 | GPIO32 | X1.8 (IO32/A1_4/X32P) |
| 7 | GPIO33 | X1.9 (IO33/A1_5/X32N) |
| 2 | GPIO36 | X1.4 (IO36/SEN_VP/A1_0) |
| 3 | GPIO39 | X1.5 (IO39/SEN_VN/A1_3) |
| 1 | RESET_5V | D1.C |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes GPIO0, GPIO2, GPIO4, GPIO5, GPIO15, GPIO16, GPIO17 and more · connects to X1 ESP32_WROOM32 / SW2 KMR2

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | GPIO0 | SW2.B (S), SW2.B' (S1), X1.25 (IO0/A2_1) |
| 13 | GPIO2 | X1.24 (IO2/A2_2) |
| 11 | GPIO4 | X1.26 (IO4/A2_0) |
| 8 | GPIO5 | X1.29 (IO5) |
| 14 | GPIO15 | X1.23 (IO15/A2_3) |
| 10 | GPIO16 | X1.27 (IO16) |
| 9 | GPIO17 | X1.28 (IO17) |
| 7 | GPIO18 | X1.30 (IO18) |
| 6 | GPIO19 | X1.31 (IO19) |
| 5 | GPIO21 | X1.33 (IO21) |
| 2 | GPIO22 | X1.36 (IO22) |
| 1 | GPIO23 | X1.37 (IO23) |
| 4 | RXD_5V | D2.C, JP1.3 |
| 3 | TXD | JP1.2, X1.35 (TXD0) |
| 15 | VBAT | D6.A, X2.2 |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXD_5V, TXD, VIN · connects to D2 1n4148 / X1 ESP32_WROOM32

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D3.C, JP2.15, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), U1.2 (GND) and 5 more in the pin evidence |
| 3 | RXD_5V | D2.C, JP5.4 |
| 2 | TXD | JP5.3, X1.35 (TXD0) |
| 4 | VIN | D5.A |
| 1 | unconnected-(JP1-Pad1) | — |
| 5 | unconnected-(JP1-Pad5) | — |
