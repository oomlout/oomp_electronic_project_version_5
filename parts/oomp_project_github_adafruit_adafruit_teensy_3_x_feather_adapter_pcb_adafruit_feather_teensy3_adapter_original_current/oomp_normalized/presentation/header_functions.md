# Adafruit Feather Teensy3 Adapter Original · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3, 4, 5, 6, 8, 9, 10 and more · connects to U$1 TEENSY_3.1_ALL_PINS

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3 | U$1.3 (3/CAN-TX/PWM) |
| 8 | 4 | U$1.4 (4/CAN-RX-PWM) |
| 4 | 5 | U$1.5 (5/PWM) |
| 5 | 6 | U$1.6 (6/PWM) |
| 10 | 8 | U$1.8 (8/TX3) |
| 6 | 9 | U$1.9 (9/RX2/PWM) |
| 7 | 10 | U$1.10 (10/TX2/PWM) |
| 11 | SCL | U$1.19/A5 (19/A5/T/SCL0) |
| 12 | SDA | U$1.18/A4 (18/A4/T/SDA0) |
| 1 | VBAT | C3.1, D4.A, R3.1, U$1.VBAT, U3.3 (VBAT), X1.2 |
| 3 | VBUS | C6.1, CHG0.A, D4.C, U$1.VIN, U3.4 (VDD) |
| 2 | unconnected-(JP3-Pad2) | — |

## JP1 · SPI access + UART serial

Exposes +3V3, A0, A1, A2, A3, A6, A14 and more · connects to U$1 TEENSY_3.1_ALL_PINS / SJ1 SOLDERJUMPERCLOSED

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C7.1, C8.1, U$1.3.3V, U$1.3.3V1 (3.3V) |
| 8 | A0 | U$1.14/A0 |
| 11 | A1 | U$1.15/A1 (15/A1/T) |
| 9 | A2 | U$1.16/A2 (16/A2/T) |
| 10 | A3 | U$1.17/A3 (17/A3/T) |
| 7 | A6 | U$1.20/A6 (20/A6/PWM) |
| 12 | A14 | U$1.RESET/DAC (A14/DAC) |
| 14 | AREF | U$1.AREF |
| 1 | GND | C3.2, C6.2, C7.2, C8.2, R6.2, R8.2, U$1.GND, U$1.GND1 (GND), U3.2 (VSS), X1.1 |
| 13 | GND | C3.2, C6.2, C7.2, C8.2, R6.2, R8.2, U$1.GND, U$1.GND1 (GND), U3.2 (VSS), X1.1 |
| 4 | MISO | U$1.12 (12/MISO) |
| 5 | MOSI | U$1.11 (11/MOSI) |
| 16 | RST/BOOT | SJ1.1 |
| 3 | RX | U$1.0 (0/RX1/T) |
| 6 | SCK | U$1.13 (13/SCK/LED) |
| 2 | TX | U$1.1 (1/TX1/T) |
