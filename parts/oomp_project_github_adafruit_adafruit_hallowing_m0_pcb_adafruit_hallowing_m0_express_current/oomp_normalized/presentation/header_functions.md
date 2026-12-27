# Adafruit Hallowing M0 Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

## MS1 · Feather host

SDA and SCL reach the accelerometer. MISO, MOSI, SCK, TX and RX reach the SAMD. Check shared pins.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C4.1, C5.1, C7.1, C8.1, C11.1, IC4.1 (VDDIO), IC4.13 (ADC3), IC4.14 (VDD), IC4.15 (ADC2), IC4.16 (ADC1), IC4.8 (CS) and 23 more in the pin evidence |
| 2' | +3V3 | C2.1, C4.1, C5.1, C7.1, C8.1, C11.1, IC4.1 (VDDIO), IC4.13 (ADC3), IC4.14 (VDD), IC4.15 (ADC2), IC4.16 (ADC1), IC4.8 (CS) and 23 more in the pin evidence |
| 5 | A0 | U$4.3 (PA02/EINT2/AIN0/Y0/VOUT), VR2.3 (E) |
| 5' | A0 | U$4.3 (PA02/EINT2/AIN0/Y0/VOUT), VR2.3 (E) |
| 6 | A1 | R3.2, U$4.7 (PB08/I8/AIN2/SERCOM4.0), U4.1_E (E) |
| 6' | A1 | R3.2, U$4.7 (PB08/I8/AIN2/SERCOM4.0), U4.1_E (E) |
| 7 | A2 | TP3.P$1 (SEW), U$4.8 (PB09/I9/AIN3/SERCOM4.1) |
| 7' | A2 | TP3.P$1 (SEW), U$4.8 (PB09/I9/AIN3/SERCOM4.1) |
| 8 | A3 | TP4.P$1 (SEW), U$4.9 (PA04/EINT4/VREFB/AIN4/SERCOM0.0) |
| 8' | A3 | TP4.P$1 (SEW), U$4.9 (PA04/EINT4/VREFB/AIN4/SERCOM0.0) |
| 9 | A4 | TP28.P$1 (SEW), U$4.10 (PA05/EINT5/AIN5/SERCOM0.1) |
| 9' | A4 | TP28.P$1 (SEW), U$4.10 (PA05/EINT5/AIN5/SERCOM0.1) |
| 10 | A5 | TP29.P$1 (SEW), U$4.11 (PA06/EINT6/AIN6/SERCOM0.2) |
| 10' | A5 | TP29.P$1 (SEW), U$4.11 (PA06/EINT6/AIN6/SERCOM0.2) |
| 3 | AREF | C14.1, U$4.4 (PA03/EINT3/VREFA/AIN1) |
| 3' | AREF | C14.1, U$4.4 (PA03/EINT3/VREFA/AIN1) |
| 19 | D5 | U$4.24 (PA15/I15/SERCOM2+4.3) |
| 19' | D5 | U$4.24 (PA15/I15/SERCOM2+4.3) |
| 20 | D6 | U$4.27 (PA18/I2/SERCOM1+3.2) |
| 20' | D6 | U$4.27 (PA18/I2/SERCOM1+3.2) |
| 21 | D9 | U$4.28 (PA19/I3/SERCOM1+3.3/I2SD0) |
| 21' | D9 | U$4.28 (PA19/I3/SERCOM1+3.3/I2SD0) |
| 22 | D10 | U$4.29 (PA20/I4/SERCOM3+5.2/I2SSC) |
| 22' | D10 | U$4.29 (PA20/I4/SERCOM3+5.2/I2SSC) |
| 23 | D11 | U$4.30 (PA21/I5/SERCOM3+5.3/I2SFS0) |
| 23' | D11 | U$4.30 (PA21/I5/SERCOM3+5.3/I2SFS0) |
| 24 | D12 | U$4.31 (PA22/I2C/I6/SERCOM3+5.0) |
| 24' | D12 | U$4.31 (PA22/I2C/I6/SERCOM3+5.0) |
| 25 | D13 | R7.1, U$4.32 (PA23/I2C/I7/SERCOM3+5.1/SOF) |
| 25' | D13 | R7.1, U$4.32 (PA23/I2C/I7/SERCOM3+5.1/SOF) |
| 27 | EN | R1.4 (1), SW2.P1, U2.3 (EN) |
| 27' | EN | R1.4 (1), SW2.P1, U2.3 (EN) |
| 16 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2 and 47 more in the pin evidence |
| 16' | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2 and 47 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2 and 47 more in the pin evidence |
| 4' | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2 and 47 more in the pin evidence |
| 13 | MISO | U$4.48 (PB03/I3/AIN11/SERCOM5.1) |
| 13' | MISO | U$4.48 (PB03/I3/AIN11/SERCOM5.1) |
| 12 | MOSI | TFT0.8 (DATA), U$4.37 (PB22/I6/SERCOM5.2) |
| 12' | MOSI | TFT0.8 (DATA), U$4.37 (PB22/I6/SERCOM5.2) |
| 14 | RX | U$4.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 14' | RX | U$4.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 11 | SCK | TFT0.9 (CLOCK), U$4.38 (PB23/I7/SERCOM5.3) |
| 11' | SCK | TFT0.9 (CLOCK), U$4.38 (PB23/I7/SERCOM5.3) |
| 18 | SCL | I2C0.4 (SCL), IC4.4 (SCL), R4.4 (1), U$4.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 18' | SCL | I2C0.4 (SCL), IC4.4 (SCL), R4.4 (1), U$4.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 17 | SDA | I2C0.3 (SDA), IC4.6 (SDA), R4.1, U$4.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 17' | SDA | I2C0.3 (SDA), IC4.6 (SDA), R4.1, U$4.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 15 | TX | U$4.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 15' | TX | U$4.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 28 | VBAT | C3.1, Q1.3 (D), R1.8 (2), U3.3 (VBAT), X1.2 |
| 28' | VBAT | C3.1, Q1.3 (D), R1.8 (2), U3.3 (VBAT), X1.2 |
| 26 | VBUS | CHG0.A, D4.A, Q1.1 (G), R1.3 (1), U3.4 (VDD), X3.VBUS |
| 26' | VBUS | CHG0.A, D4.A, Q1.1 (G), R1.3 (1), U3.4 (VDD), X3.VBUS |
| 1 | ~{RESET} | SW1.1 (P), SW1.3 (P1), TP5.P$1, U$4.40 (/RESET) |
| 1' | ~{RESET} | SW1.1 (P), SW1.3 (P1), TP5.P$1, U$4.40 (/RESET) |
