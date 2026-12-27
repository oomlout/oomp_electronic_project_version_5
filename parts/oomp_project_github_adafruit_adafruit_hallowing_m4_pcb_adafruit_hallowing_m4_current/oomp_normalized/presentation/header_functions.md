# Adafruit Hallowing M4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

## MS2 · Feather host

SCL_3V and SDA_3V reach IC2. SCK, MISO, MOSI, RX and TX reach the SAMD. D13 also carries JACDAC.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C12.1, C16.1, C18.1, C23.1, C24.1, C28.1, C29.1, C30.1, FB1.1 (P$1), IC2.3 (VDDIO), IC2.7 (VDD), Q7.2 (G) and 18 more in the pin evidence |
| 2B | +3V3 | C12.1, C16.1, C18.1, C23.1, C24.1, C28.1, C29.1, C30.1, FB1.1 (P$1), IC2.3 (VDDIO), IC2.7 (VDD), Q7.2 (G) and 18 more in the pin evidence |
| 5 | A0 | C31.1, U$63.3 (PA02/EINT2/AIN0/VOUT0) |
| 5B | A0 | C31.1, U$63.3 (PA02/EINT2/AIN0/VOUT0) |
| 6 | A1 | U$63.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 6B | A1 | U$63.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 7 | A2 | R5.1, TP29.P$1 (SEW), U$63.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 7B | A2 | R5.1, TP29.P$1 (SEW), U$63.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 8 | A3 | R4.1, TP28.P$1 (SEW), U$63.12 (PB09/I9/AIN3/SERCOM4.1) |
| 8B | A3 | R4.1, TP28.P$1 (SEW), U$63.12 (PB09/I9/AIN3/SERCOM4.1) |
| 9 | A4 | R2.1, TP4.P$1 (SEW), U$63.11 (PB08/I8/AIN2/SERCOM4.0) |
| 9B | A4 | R2.1, TP4.P$1 (SEW), U$63.11 (PB08/I8/AIN2/SERCOM4.0) |
| 10 | A5 | R1.1, TP3.P$1 (SEW), U$63.13 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 10B | A5 | R1.1, TP3.P$1 (SEW), U$63.13 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 3 | AVCC | C32.1, C33.1, FB1.2 (P$2), U$63.4 (PA03/I3/VREFA/AIN1), U$63.8 (VDDANA) |
| 3B | AVCC | C32.1, C33.1, FB1.2 (P$2), U$63.4 (PA03/I3/VREFA/AIN1), U$63.8 (VDDANA) |
| 16 | D4 | U$63.31 (PA14/I14/SERCOM2+4.2) |
| 16B | D4 | U$63.31 (PA14/I14/SERCOM2+4.2) |
| 19 | D5 | U$63.35 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 19B | D5 | U$63.35 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 20 | D6 | U$63.36 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 20B | D6 | U$63.36 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 21 | D9 | U$63.37 (PA18/I2/SERCOM1+3.2) |
| 21B | D9 | U$63.37 (PA18/I2/SERCOM1+3.2) |
| 22 | D10 | U$63.38 (PA19/I3/SERCOM1+3.3) |
| 22B | D10 | U$63.38 (PA19/I3/SERCOM1+3.3) |
| 23 | D11 | U$63.41 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 23B | D11 | U$63.41 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 24 | D12 | U$63.42 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 24B | D12 | U$63.42 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 25 | D13_JACDAC | R10.1, U$63.44 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1), X2.ID |
| 25B | D13_JACDAC | R10.1, U$63.44 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1), X2.ID |
| 27 | EN | R15.4 (1), U6.3 (EN) |
| 27B | EN | R15.4 (1), U6.3 (EN) |
| 4 | GND | C12.2, C16.2, C17.2, C18.2, C19.2, C21.2, C22.2, C23.2, C24.2, C25.1, C26.2, C27.2 and 48 more in the pin evidence |
| 4B | GND | C12.2, C16.2, C17.2, C18.2, C19.2, C21.2, C22.2, C23.2, C24.2, C25.1, C26.2, C27.2 and 48 more in the pin evidence |
| 13 | MISO | U$63.49 (PB22/I6/SERCOM1+5.2) |
| 13B | MISO | U$63.49 (PB22/I6/SERCOM1+5.2) |
| 12 | MOSI | U$63.50 (PB23/I7/SERCOM1+5.3) |
| 12B | MOSI | U$63.50 (PB23/I7/SERCOM1+5.3) |
| 14 | RX | U$63.26 (PB13/I13/SERCOM4.1/I2SMCK1) |
| 14B | RX | U$63.26 (PB13/I13/SERCOM4.1/I2SMCK1) |
| 11 | SCK | U$63.43 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI) |
| 11B | SCK | U$63.43 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI) |
| 18 | SCL_3V | IC2.12 (SCL), Q7.4 (S), R27.6 (2), U$63.30 (PA13/I13/I2C/SERCOM2.1+4.0) |
| 18B | SCL_3V | IC2.12 (SCL), Q7.4 (S), R27.6 (2), U$63.30 (PA13/I13/I2C/SERCOM2.1+4.0) |
| 17 | SDA_3V | IC2.2 (SDA), Q7.1 (S), R27.7 (2), U$63.29 (PA12/I12/I2C/SERCOM2.0+4.1) |
| 17B | SDA_3V | IC2.2 (SDA), Q7.1 (S), R27.7 (2), U$63.29 (PA12/I12/I2C/SERCOM2.0+4.1) |
| 15 | TX | U$63.25 (PB12/I12/SERCOM4.0/I2SCK1) |
| 15B | TX | U$63.25 (PB12/I12/SERCOM4.0/I2SCK1) |
| 28 | VBAT | C17.1, Q5.3 (D), R15.8 (2), U7.3 (VBAT), X4.2 |
| 28B | VBAT | C17.1, Q5.3 (D), R15.8 (2), U7.3 (VBAT), X4.2 |
| 26 | VBUS | CHG1.A, D3.A, Q5.1 (G), R15.3 (1), U7.4 (VDD), X2.VBUS |
| 26B | VBUS | CHG1.A, D3.A, Q5.1 (G), R15.3 (1), U7.4 (VDD), X2.VBUS |
| 1 | ~{RESET} | C25.2, R19.2, SW3.A (P), SW3.A' (P1), U$63.52 (~{RESET}) |
| 1B | ~{RESET} | C25.2, R19.2, SW3.A (P), SW3.A' (P1), U$63.52 (~{RESET}) |
