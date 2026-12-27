# Adafruit ESP32 S3rse TFT Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check assembly for S3 module on S2 footprint, AP2112 or RT9080 regulator.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | U1.9 (IO5) |
| 9 | D6 | U1.10 (IO6) |
| 8 | D9 | U1.13 (IO9) |
| 7 | D10 | U1.14 (IO10) |
| 6 | D11 | U1.15 (IO11) |
| 5 | D12 | U1.16 (IO12) |
| 4 | D13 | R10.1, U1.17 (IO13) |
| 2 | EN | R7.1, U2.3 (EN) |
| 11 | SCL | CONN1.4 (SCL), R13.2 (1), U1.8 (IO4), U4.4 (SCK), X2.7 (SCL) |
| 12 | SDA | CONN1.3 (SDA), R13.3 (1), U1.7 (IO3), U4.3 (SDI), X2.8 (SDA) |
| 1 | VBAT | C3.1, Q3.3 (D), U3.3 (VBAT), X1.2, X2.2 (CELL), X2.3 (VDD) |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R12.2, U3.4 (VDD), X3.A4B9 (VBUS), X3.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. MOSI and SCK also feed DISP1.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | 3.3V | C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, R1.2, SW3.A (P), SW3.A' (P1), SW5.A (P), SW5.A' (P1), U1.3 (3V3) and 1 more in the pin evidence |
| 15 | 3.3V | C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, R1.2, SW3.A (P), SW3.A' (P1), SW5.A (P), SW5.A' (P1), U1.3 (3V3) and 1 more in the pin evidence |
| 12 | A0 | U1.22 (IO18/DAC2) |
| 11 | A1 | U1.21 (IO17/DAC1) |
| 10 | A2 | U1.20 (IO16) |
| 9 | A3 | U1.19 (IO15) |
| 8 | A4 | U1.18 (IO14) |
| 7 | A5 | U1.12 (IO8) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 67 more in the pin evidence |
| 4 | MISO | U1.33 (IO37) |
| 5 | MOSI | DISP1.3 (DATA), U1.31 (IO35) |
| 16 | RESET | C4.1, R1.1, SW2.B (S), SW2.B' (S1), SW4.B (S), SW4.B' (S1), U1.45 (EN) |
| 3 | RX | U1.34 (IO38) |
| 6 | SCK | DISP1.4 (CLOCK), U1.32 (IO36) |
| 2 | TX | U1.35 (IO39/TCK) |
| 1 | TXD0 | U1.39 (TXD0) |
