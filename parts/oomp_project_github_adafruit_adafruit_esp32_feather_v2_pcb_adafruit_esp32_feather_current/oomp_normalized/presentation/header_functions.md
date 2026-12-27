# Adafruit ESP32 Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R7.1, U2.3 (EN) |
| 5 | IO12_A11 | X3.19 (IO12/A2_5) |
| 4 | IO13_A12 | R10.1, X3.20 (IO13/A2_4) |
| 10 | IO14_A6 | X3.18 (IO14/A2_6) |
| 8 | IO15_A8 | X3.21 (IO15/A2_3) |
| 6 | IO27_A10 | X3.17 (IO27/A2_7) |
| 9 | IO32_A7 | X3.12 (IO32/A1_4/X32P) |
| 7 | IO33_A9 | X3.13 (IO33/A1_5/X32N) |
| 11 | SCL | CONN1.4 (SCL), X3.26 (IO20) |
| 12 | SDA | CONN1.3 (SDA), X3.34 (IO22) |
| 1 | VBAT | C3.1, Q3.3 (D), R1.2, U3.3 (VBAT), X1.2 |
| 3 | VBUS | C11.1, CHG0.A, D4.A, IC3.7 (REGIN), Q3.1 (G), R9.7 (2), R9.8 (2), R12.2, U3.4 (VDD), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. 

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, C8.1, C9.1, C13.1, R9.5 (2), R13.1, U2.5 (OUT), X3.3 (3.3V) |
| 12 | A0_DAC2 | X3.16 (IO26/DAC2/A2_9) |
| 11 | A1_DAC1 | X3.15 (IO25/DAC1/A2_8) |
| 10 | A2_I34 | X3.9 (I34/A1_6) |
| 9 | A3_I39 | X3.7 (I39/A1_3) |
| 8 | A4_I36 | X3.4 (I36/A1_0) |
| 7 | A5_IO4 | X3.24 (IO4/A2_0) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 57 more in the pin evidence |
| 1 | I37 | X3.5 (I37/A1_1) |
| 4 | MISO | X3.35 (IO21) |
| 5 | MOSI | X3.33 (IO19) |
| 3 | RX/IO7 | X3.27 (IO7) |
| 6 | SCK | X3.29 (IO5) |
| 2 | TX/IO8 | X3.28 (IO8) |
| 14 | unconnected-(JP1-Pad14) | — |
| 16 | ~{RESET} | C4.1, Q5.3 (D), R13.8 (2), SW2.B (S), SW2.B' (S1), X3.8 (EN) |
