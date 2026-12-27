# Adafruit ESP32 S3 TFT Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** BME280 and BME680 share VSENSOR and I²C. Check which is fitted. Verify the S3 module on S2 lands.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | U6.9 (IO5) |
| 9 | D6 | U6.10 (IO6) |
| 8 | D9 | U6.13 (IO9) |
| 7 | D10 | U6.14 (IO10) |
| 6 | D11 | U6.15 (IO11) |
| 5 | D12 | U6.16 (IO12) |
| 4 | D13 | R10.1, U6.17 (IO13) |
| 2 | EN | R7.1, U2.3 (EN) |
| 11 | SCL | CONN1.4 (SCL), IC1.C2 (SCL), IC2.4 (SCK), R3.8 (2), U4.4 (SCK), U6.37 (IO41/TDI) |
| 12 | SDA | CONN1.3 (SDA), IC1.C1 (SDA), IC2.3 (SDI), R3.7 (2), U4.3 (SDI), U6.38 (IO42/TMS) |
| 1 | VBAT | C3.1, IC1.A3 (VDD), Q3.3 (D), U3.3 (VBAT), X1.2 |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R12.2, U3.4 (VDD), X3.A4B9 (VBUS), X3.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. MOSI and SCK also feed DISP1.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | 3.3V | C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, DISP1.12 (LEDA), R1.2, U2.5 (OUT), U6.3 (3V3) |
| 15 | 3.3V | C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, DISP1.12 (LEDA), R1.2, U2.5 (OUT), U6.3 (3V3) |
| 12 | A0 | U6.22 (IO18/DAC2) |
| 11 | A1 | U6.21 (IO17/DAC1) |
| 10 | A2 | U6.20 (IO16) |
| 9 | A3 | U6.19 (IO15) |
| 8 | A4 | U6.18 (IO14) |
| 7 | A5 | U6.12 (IO8) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 66 more in the pin evidence |
| 4 | MISO | U6.33 (IO37) |
| 5 | MOSI | DISP1.3 (DATA), U6.31 (IO35) |
| 16 | RESET | C4.1, R1.1, SW2.B (S), SW2.B' (S1), U6.45 (EN) |
| 3 | RX | U6.6 (IO2) |
| 6 | SCK | DISP1.4 (CLOCK), U6.32 (IO36) |
| 2 | TX | U6.5 (IO1) |
| 1 | TXD0 | U6.39 (TXD0) |
