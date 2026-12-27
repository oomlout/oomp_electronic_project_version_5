# Adafruit Feather M4 Express CAN · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | U$14.35 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 9 | D6 | U$14.37 (PA18/I2/SERCOM1+3.2) |
| 8 | D9 | U$14.38 (PA19/I3/SERCOM1+3.3) |
| 7 | D10 | U$14.41 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 6 | D11 | U$14.42 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 5 | D12 | U$14.43 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI) |
| 4 | D13 | R7.1, U$14.44 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1) |
| 2 | EN | R3.1, U2.3 (EN) |
| 11 | SCL | U$14.30 (PA13/I13/I2C/SERCOM2.1+4.0) |
| 12 | SDA | U$14.29 (PA12/I12/I2C/SERCOM2.0+4.1) |
| 1 | VBAT | C3.1, Q3.3 (D), R9.8 (2), U3.3 (VBAT), X1.2 |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R9.6 (2), U3.4 (VDD), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. 

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C5.1, C7.1, C8.1, C10.1, C11.1, IC1.5 (VIO), R4.1, R5.2, R6.1, SJ1.2, U$14.16 (PA07/I7/AIN7/SERCOM0.3), U$14.21 (VDDIO_0) and 6 more in the pin evidence |
| 12 | A0 | U$14.3 (PA02/EINT2/AIN0/VOUT0) |
| 11 | A1 | U$14.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 10 | A2 | U$14.11 (PB08/I8/AIN2/SERCOM4.0) |
| 9 | A3 | U$14.12 (PB09/I9/AIN3/SERCOM4.1) |
| 8 | A4 | U$14.13 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 7 | A5 | U$14.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 14 | AREF | C14.1, SJ1.1, U$14.4 (PA03/I3/VREFA/AIN1) |
| 1 | D4 | U$14.31 (PA14/I14/SERCOM2+4.2) |
| 13 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.1, C13.2, C14.2 and 27 more in the pin evidence |
| 4 | MISO | U$14.49 (PB22/I6/SERCOM1+5.2) |
| 5 | MOSI | U$14.50 (PB23/I7/SERCOM1+5.3) |
| 3 | RX_D0 | U$14.40 (PB17/SERCOM5.1/I2SMCK0) |
| 6 | SCK | U$14.36 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 2 | TX_D1 | U$14.39 (PB16/I0/SERCOM5.0/I2SCK0) |
| 16 | ~{RESET} | C12.2, R4.2, SW1.A (P), SW1.A' (P1), U$14.52 (~{RESET}) |
