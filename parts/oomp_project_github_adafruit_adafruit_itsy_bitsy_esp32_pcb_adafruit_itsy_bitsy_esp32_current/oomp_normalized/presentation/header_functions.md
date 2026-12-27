# Adafruit Itsy Bitsy ESP32 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check IC4 CH9102F against CP2102N-24, Q5 dual NPN against dual MOSFET and IC1 AHCT against AHC before reuse.

## JP2 · I²C access + UART serial

Exposes D5_5V, D7, D12, D13, D14, D32, D33 and more · connects to X3 ESP32-PICO-MINI-02MINI / CONN1 STEMMA_I2C_QTRA

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5_5V | IC1.4 (O) |
| 9 | D7 | X3.27 (IO7) |
| 5 | D12 | X3.19 (IO12/A2_5) |
| 4 | D13 | R2.1, X3.20 (IO13/A2_4) |
| 6 | D14 | X3.18 (IO14/A2_6) |
| 8 | D32 | X3.12 (IO32/A1_4/X32P) |
| 7 | D33 | X3.13 (IO33/A1_5/X32N) |
| 2 | GND | C1.1, C3.1, C4.1, C5.1, C7.1, C8.1, C10.2, C14.2, C15.2, C22.2, CONN1.1 (GND), CONN1.MT1 (MT) and 55 more in the pin evidence |
| 14 | RX | X3.28 (IO8) |
| 11 | SCL | CONN1.4 (SCL), X3.17 (IO27/A2_7) |
| 12 | SDA | CONN1.3 (SDA), X3.21 (IO15/A2_3) |
| 13 | TX | X3.26 (IO20) |
| 1 | VBAT | D3.A, X1.2 |
| 3 | VBUS | C15.1, D1.A, IC4.7 (REGIN), R5.2, X4.VBUS |

## JP4 · SPI access

Access the synchronous serial bus · Exposes 3.3V, A0, A1, A2, A3, A4, A5 and more · connects to X3 ESP32-PICO-MINI-02MINI / R1 10K

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | 3.3V | C1.2, C3.2, C4.2, C5.2, C8.2, CONN1.2 (V+), R4.2, R8.2, U2.5 (OUT), X3.3 (3.3V) |
| 10 | A0 | X3.15 (IO25/DAC1/A2_8) |
| 9 | A1 | X3.16 (IO26/DAC2/A2_9) |
| 8 | A2 | X3.24 (IO4/A2_0) |
| 7 | A3 | X3.6 (I38/A1_2) |
| 6 | A4 | X3.5 (I37/A1_1) |
| 5 | A5 | X3.4 (I36/A1_0) |
| 12 | EN | R1.1, U2.3 (EN) |
| 1 | GND | C1.1, C3.1, C4.1, C5.1, C7.1, C8.1, C10.2, C14.2, C15.2, C22.2, CONN1.1 (GND), CONN1.MT1 (MT) and 55 more in the pin evidence |
| 2 | MISO | X3.34 (IO22) |
| 3 | MOSI | X3.35 (IO21) |
| 4 | SCK | X3.33 (IO19) |
| 11 | VHI | C7.2, D1.C, D3.C, IC1.5 (VCC), R1.2, U2.1 (IN) |
| 14 | ~{RESET} | C14.1, Q5.3 (D), R4.1, SW1.B (S), SW1.B' (S1), X3.8 (EN) |
