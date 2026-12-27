# Adafruit HUZZAH32 ESP32 Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes EN, IO12_A11, IO13_A12, IO14_A6, IO15_A8, IO27_A10, IO32_A7 and more · connects to X2 ESP32_WROOM32_SKINNY / R7 100K

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R7.1, U2.3 (EN) |
| 5 | IO12_A11 | X2.14 (IO12/A2_5) |
| 4 | IO13_A12 | R10.1, X2.16 (IO13/A2_4) |
| 10 | IO14_A6 | X2.13 (IO14/A2_6) |
| 8 | IO15_A8 | X2.23 (IO15/A2_3) |
| 6 | IO27_A10 | X2.12 (IO27/A2_7) |
| 9 | IO32_A7 | X2.8 (IO32/A1_4/X32P) |
| 7 | IO33_A9 | X2.9 (IO33/A1_5/X32N) |
| 11 | SCL | X2.36 (IO22) |
| 12 | SDA | X2.37 (IO23) |
| 1 | VBAT | C3.1, Q3.3 (D), R1.2, U3.3 (VBAT), X1.2 |
| 3 | VBUS | CHG0.A, D4.A, IC1.8 (VBUS), Q3.1 (G), R12.2, U3.4 (VDD), X4.VBUS |

## JP1 · SPI access

Access the synchronous serial bus · Exposes 3.3V, A0_DAC2, A1_DAC1, A2_I34, A3_I39, A4_IO36, A5_IO4 and more · connects to X2 ESP32_WROOM32_SKINNY / SW2 KMR2

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, C7.1, C8.1, IC1.5 (VIO), IC1.6 (VDD), IC1.7 (REGIN), R13.3 (1), U2.5 (OUT), X2.2 (3.3V) |
| 12 | A0_DAC2 | X2.11 (IO26/DAC2/A2_9) |
| 11 | A1_DAC1 | X2.10 (IO25/DAC1/A2_8) |
| 10 | A2_I34 | X2.6 (I34/A1_6) |
| 9 | A3_I39 | X2.5 (IO39/SEN_VN/A1_3) |
| 8 | A4_IO36 | X2.4 (IO36/SEN_VP/A1_0) |
| 7 | A5_IO4 | X2.26 (IO4/A2_0) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, C7.2, C8.2, D3.C, IC1.2 (GND), IC1.THERM (TP), R3.1, R4.1 and 17 more in the pin evidence |
| 3 | IO16 | X2.27 (IO16) |
| 2 | IO17 | X2.28 (IO17) |
| 1 | IO21 | X2.33 (IO21) |
| 4 | MISO | X2.31 (IO19) |
| 5 | MOSI | X2.30 (IO18) |
| 16 | RESET | C4.1, Q1.3 (C), R13.6 (2), SW2.B (S), SW2.B' (S1), X2.3 (EN) |
| 6 | SCK | X2.29 (IO5) |
| 14 | unconnected-(JP1-Pad14) | — |
