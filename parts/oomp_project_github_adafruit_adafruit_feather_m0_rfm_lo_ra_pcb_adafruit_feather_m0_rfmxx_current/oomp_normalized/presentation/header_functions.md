# Adafruit Feather M0 RFMxx · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Antenna feed

Exposes ANT · connects to U4 RFM69HCW / X4 uFL

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/antenna`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | U4.1P (ANT), X4.3 (SIGNAL) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes D5, D6, D9, D10, D11, D12, D13 and more · connects to U$4 ATSAMD21G18_QFN / R3 100k

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | U$4.24 (PA15/I15/SERCOM3+4.3) |
| 9 | D6 | U$4.29 (PA20/I4/SERCOM3+5.2/I2SSC) |
| 8 | D9 | R3.2, R6.1, U$4.12 (PA07/I7/AIN7/SERCOM0.3/I2SD0) |
| 7 | D10 | U$4.27 (PA18/I2/SERCOM1+3.2) |
| 6 | D11 | U$4.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 5 | D12 | U$4.28 (PA19/I3/SERCOM1+3.3/I2SD0) |
| 4 | D13 | R7.1, U$4.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 2 | EN | R1.2, U2.3 (EN) |
| 11 | SCL | U$4.32 (PA23/I2C/I7/SERCOM3+5.1/SOF) |
| 12 | SDA | U$4.31 (PA22/I2C/I6/SERCOM3+5.0) |
| 1 | VBAT | C3.1, D1.A, R3.1, U3.3 (VBAT), X1.2 |
| 3 | VBUS | C6.1, CHG0.A, D1.C, R1.1, U2.1 (IN), U3.4 (VDD), X3.VBUS |

## JP1 · SPI access

Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to U$4 ATSAMD21G18_QFN / U4 RFM69HCW

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C5.1, C7.1, C8.1, C9.1, U$4.17 (VDDIO), U$4.36 (VDDIO), U$4.44 (VDDIN), U$4.6 (VDDA), U2.5 (OUT), U4.5P (VDD) |
| 12 | A0 | U$4.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 11 | A1 | U$4.7 (PB08/I8/AIN2/SERCOM4.0) |
| 10 | A2 | U$4.8 (PB09/I9/AIN3/SERCOM4.1) |
| 9 | A3 | U$4.9 (PA04/EINT4/VREFB/AIN4/SERCOM0.0) |
| 8 | A4 | U$4.10 (PA05/EINT5/AIN5/SERCOM0.1) |
| 7 | A5 | U$4.47 (PB02/I2/AIN10/SERCOM5.0) |
| 14 | AREF | C14.1, U$4.4 (PA03/EINT3/VREFA/AIN1) |
| 3 | D0 | U$4.16 (PA11/I11/AIN19/SERCOM0+2.3/I2SF0) |
| 2 | D1 | U$4.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 1 | DIO1 | U4.7P (DIO1) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C14.2, L0.C, R6.2 and 23 more in the pin evidence |
| 4 | MISO | U$4.21 (PA12/I12/I2C/SERCOM2+4.0), U4.10P (MISO) |
| 5 | MOSI | U$4.19 (PB10/I10/SERCOM4.2/I2SMC), U4.11P (MOSI) |
| 6 | SCK | U$4.20 (PB11/I11/SERCOM4.3/I2SCL), U4.12P (SCK) |
| 16 | ~{RESET} | SW1.1 (P), SW1.3 (P1), U$4.40 (/RESET) |

## JP5 · Radio digital I/O

Access DIO2, DIO3 and DIO5 on the RFM69HCW.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DIO2 | U4.8P (DIO2) |
| 2 | DIO3 | U4.3P (DIO3) |
| 1 | DIO5 | U4.15P (DIO5) |
