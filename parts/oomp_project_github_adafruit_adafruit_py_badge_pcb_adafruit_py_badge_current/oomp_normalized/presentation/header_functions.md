# Adafruit Py Badge · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

## MS1 · Feather host

SDA and SCL reach the accelerometer. MISO, MOSI, SCK, TX and RX reach the SAMD. Check shared pins.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | A0.B (S), A0.B' (S1), B0.B (S), B0.B' (S1), C1.1, C2.1, C4.1, C5.1, C7.1, C8.1, C11.1, C12.1 and 41 more in the pin evidence |
| 2B | +3V3 | A0.B (S), A0.B' (S1), B0.B (S), B0.B' (S1), C1.1, C2.1, C4.1, C5.1, C7.1, C8.1, C11.1, C12.1 and 41 more in the pin evidence |
| 5 | A0 | C9.1, U$24.3 (PA02/EINT2/AIN0/VOUT0) |
| 5B | A0 | C9.1, U$24.3 (PA02/EINT2/AIN0/VOUT0) |
| 6 | A1 | U$24.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 6B | A1 | U$24.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 7 | A2 | U$24.11 (PB08/I8/AIN2/SERCOM4.0) |
| 7B | A2 | U$24.11 (PB08/I8/AIN2/SERCOM4.0) |
| 8 | A3 | U$24.12 (PB09/I9/AIN3/SERCOM4.1) |
| 8B | A3 | U$24.12 (PB09/I9/AIN3/SERCOM4.1) |
| 9 | A4 | U$24.13 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 9B | A4 | U$24.13 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 10 | A5 | U$24.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 10B | A5 | U$24.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 3 | AVCC | C13.1, C16.1, FB1.2 (P$2), U$24.4 (PA03/I3/VREFA/AIN1), U$24.8 (VDDANA) |
| 3B | AVCC | C13.1, C16.1, FB1.2 (P$2), U$24.4 (PA03/I3/VREFA/AIN1), U$24.8 (VDDANA) |
| 16 | D4 | U$24.31 (PA14/I14/SERCOM2+4.2) |
| 16B | D4 | U$24.31 (PA14/I14/SERCOM2+4.2) |
| 19 | D5 | U$24.35 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 19B | D5 | U$24.35 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 20 | D6 | U$24.37 (PA18/I2/SERCOM1+3.2) |
| 20B | D6 | U$24.37 (PA18/I2/SERCOM1+3.2) |
| 21 | D9 | U$24.38 (PA19/I3/SERCOM1+3.3) |
| 21B | D9 | U$24.38 (PA19/I3/SERCOM1+3.3) |
| 22 | D10 | U$24.41 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 22B | D10 | U$24.41 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 23 | D11 | U$24.42 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 23B | D11 | U$24.42 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 24 | D12 | U$24.43 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI) |
| 24B | D12 | U$24.43 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI) |
| 25 | D13 | R7.1, U$24.44 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1) |
| 25B | D13 | R7.1, U$24.44 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1) |
| 27 | EN | R1.4 (1), U2.3 (EN) |
| 27B | EN | R1.4 (1), U2.3 (EN) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 66 more in the pin evidence |
| 4B | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 66 more in the pin evidence |
| 13 | MISO | U$24.49 (PB22/I6/SERCOM1+5.2) |
| 13B | MISO | U$24.49 (PB22/I6/SERCOM1+5.2) |
| 12 | MOSI | U$24.50 (PB23/I7/SERCOM1+5.3) |
| 12B | MOSI | U$24.50 (PB23/I7/SERCOM1+5.3) |
| 14 | RX | U$24.40 (PB17/SERCOM5.1/I2SMCK0) |
| 14B | RX | U$24.40 (PB17/SERCOM5.1/I2SMCK0) |
| 11 | SCK | U$24.36 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 11B | SCK | U$24.36 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 18 | SCL_3V | IC4.4 (SCL), Q4.4 (S), R4.6 (2), U$24.30 (PA13/I13/I2C/SERCOM2.1+4.0) |
| 18B | SCL_3V | IC4.4 (SCL), Q4.4 (S), R4.6 (2), U$24.30 (PA13/I13/I2C/SERCOM2.1+4.0) |
| 17 | SDA_3V | IC4.6 (SDA), Q4.1 (S), R4.7 (2), U$24.29 (PA12/I12/I2C/SERCOM2.0+4.1) |
| 17B | SDA_3V | IC4.6 (SDA), Q4.1 (S), R4.7 (2), U$24.29 (PA12/I12/I2C/SERCOM2.0+4.1) |
| 15 | TX | U$24.39 (PB16/I0/SERCOM5.0/I2SCK0) |
| 15B | TX | U$24.39 (PB16/I0/SERCOM5.0/I2SCK0) |
| 28 | VBAT | C3.1, Q1.3 (D), R1.8 (2), U3.3 (VBAT), X1.2 |
| 28B | VBAT | C3.1, Q1.3 (D), R1.8 (2), U3.3 (VBAT), X1.2 |
| 26 | VBUS | CHG0.A, D4.A, Q1.1 (G), R1.3 (1), U3.4 (VDD), X3.VBUS |
| 26B | VBUS | CHG0.A, D4.A, Q1.1 (G), R1.3 (1), U3.4 (VDD), X3.VBUS |
| 1 | !RESET | C17.2, R14.2, SW1.A' (P1), TP8.P$1, U$24.52 (~{RESET}), X2.10 (NRESET) |
| 1B | !RESET | C17.2, R14.2, SW1.A' (P1), TP8.P$1, U$24.52 (~{RESET}), X2.10 (NRESET) |

## X2 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | A0.B (S), A0.B' (S1), B0.B (S), B0.B' (S1), C1.1, C2.1, C4.1, C5.1, C7.1, C8.1, C11.1, C12.1 and 42 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 66 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 66 more in the pin evidence |
| 4 | SWCLK | R15.2, TP6.P$1, U$24.57 (PA30/I14/SERCOM1.2/SWCLK) |
| 2 | SWDIO | TP7.P$1, U$24.58 (PA31/I15/SERCOM1.3/SWDIO) |
| 9 | unconnected-(X2-GNDDETECT-Pad9) | — |
| 7 | unconnected-(X2-KEY-Pad7) | — |
| 6 | unconnected-(X2-SWO-Pad6) | — |
| 8 | unconnected-(X2-TDI-Pad8) | — |
| 10 | !RESET | C17.2, MS1.1 (~{RESET}), MS1.1B (~{RESET}), R14.2, SW1.A' (P1), TP8.P$1, U$24.52 (~{RESET}) |
