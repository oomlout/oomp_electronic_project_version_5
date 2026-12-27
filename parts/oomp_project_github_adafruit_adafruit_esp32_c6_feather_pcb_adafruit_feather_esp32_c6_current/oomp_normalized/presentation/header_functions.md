# Adafruit Feather ESP32 C6 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check assembly for C6 module on PICO footprint, AP2112 or RT9080 regulator.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | A2/IO6 | JP1.10, U1.15 (IO6/ADC1_6) |
| 10 | A3/IO5 | JP1.9, U1.10 (IO5/ADC1_5) |
| 2 | EN | R7.1, U2.3 (EN) |
| 6 | IO0 | U1.12 (IO0_BOOT0/ADC1_0) |
| 8 | IO7 | U1.16 (IO7) |
| 7 | IO8 | U1.22 (IO8) |
| 5 | IO14 | U1.19 (IO14) |
| 4 | IO15 | R10.1, U1.20 (IO15) |
| 11 | SCL | CONN1.4 (SCL), R3.1, U1.24 (IO18), U4.3 (SCL), X2.7 (SCL) |
| 12 | SDA | CONN1.3 (SDA), R3.2 (1), U1.25 (IO19), U4.4 (SDA), X2.8 (SDA) |
| 1 | VBAT | C12.1, Q3.3 (D), U3.3 (VBAT), X1.2, X2.2 (CELL), X2.3 (VDD) |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R12.2, SJ1.1, X3.A4B9 (VBUS), X3.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. 

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | 3.3V | C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, R1.2, R6.2, U1.3 (3V3), U2.5 (OUT) |
| 15 | 3.3V | C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, R1.2, R6.2, U1.3 (3V3), U2.5 (OUT) |
| 12 | A0 | U1.13 (IO1/ADC1_1) |
| 11 | A1 | U1.9 (IO4/ADC1_4) |
| 10 | A2/IO6 | JP3.9, U1.15 (IO6/ADC1_6) |
| 9 | A3/IO5 | JP3.10, U1.10 (IO5/ADC1_5) |
| 8 | A4 | U1.6 (IO3/ADC1_3) |
| 7 | A5 | U1.5 (IO2/ADC1_2) |
| 13 | GND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, CONN1.1 (GND), CONN1.MT1 (MT) and 55 more in the pin evidence |
| 1 | IO9/BOOT/NEOPIX | LED1.1 (DI), R6.1, SW1.B (S), SW1.B' (S1), U1.23 (IO9) |
| 4 | MISO | U1.29 (IO23) |
| 5 | MOSI | U1.28 (IO22) |
| 16 | RESET | C4.1, R1.1, SW2.B (S), SW2.B' (S1), U1.8 (EN) |
| 3 | RX | U1.30 (RXD0) |
| 6 | SCK | U1.27 (IO21) |
| 2 | TX | U1.31 (TXD0) |
