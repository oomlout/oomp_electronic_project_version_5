# Adafruit Itsy Bitsy M0 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes D0, D1, D5_5V, D7, D9, D10, D11 and more · connects to U$4 ATSAMD21G18 / IC1 74HCT1G125

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | D0 | U$4.16 (PA11/I11/AIN19/SERCOM0+2.3/I2SF0) |
| 13 | D1 | U$4.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 10 | D5_5V | IC1.4 (O) |
| 9 | D7 | U$4.30 (PA21/I5/SERCOM3+5.3/I2SFS0) |
| 8 | D9 | U$4.12 (PA07/I7/AIN7/SERCOM0.3/I2SD0) |
| 7 | D10 | U$4.27 (PA18/I2/SERCOM1+3.2) |
| 6 | D11 | U$4.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 5 | D12 | U$4.28 (PA19/I3/SERCOM1+3.3/I2SD0) |
| 4 | D13 | R7.1, U$4.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 2 | GND | C1.2, C5.2, C6.2, C7.2, C8.2, C14.2, IC1.1 (OE), IC1.3 (GND), L0.C, L2.4 (GND), SW1.2 (S), SW1.4 (S1) and 15 more in the pin evidence |
| 11 | SCL | U$4.32 (PA23/I2C/I7/SERCOM3+5.1/SOF) |
| 12 | SDA | U$4.31 (PA22/I2C/I6/SERCOM3+5.0) |
| 1 | VBAT | D1.A, X1.2 |
| 3 | VBUS | D2.A, X3.VBUS |

## JP4 · SPI access

Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to U$4 ATSAMD21G18 / SW1 SPST_TACT-KMR2

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | +3V3 | C5.1, C7.1, C8.1, L2.3 (VDD), R2.1, U$4.17 (VDDIO), U$4.36 (VDDIO), U$4.44 (VDDIN), U$4.6 (VDDA), U1.3 (WP#/IO2), U1.7 (HOLD#/IO3), U1.8 (VCC) and 1 more in the pin evidence |
| 10 | A0 | U$4.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 9 | A1 | U$4.7 (PB08/I8/AIN2/SERCOM4.0) |
| 8 | A2 | U$4.8 (PB09/I9/AIN3/SERCOM4.1) |
| 7 | A3 | U$4.9 (PA04/EINT4/VREFB/AIN4/SERCOM0.0) |
| 6 | A4 | U$4.10 (PA05/EINT5/AIN5/SERCOM0.1) |
| 5 | A5 | U$4.47 (PB02/I2/AIN10/SERCOM5.0) |
| 12 | AREF | C14.1, U$4.4 (PA03/EINT3/VREFA/AIN1) |
| 1 | D2 | U$4.23 (PA14/I14/SERCOM2+4.2) |
| 2 | MISO | U$4.21 (PA12/I12/I2C/SERCOM2+4.0) |
| 3 | MOSI | U$4.19 (PB10/I10/SERCOM4.2/I2SMC) |
| 4 | SCK | U$4.20 (PB11/I11/SERCOM4.3/I2SCL) |
| 11 | VHI | C6.1, D1.C, D2.C, IC1.5 (VCC), R1.1, U2.1 (IN) |
| 14 | ~{RESET} | SW1.1 (P), SW1.3 (P1), U$4.40 (/RESET) |

## JP1 · SWD debug

Connect a debugger to clock and data · Exposes D3, D4, EN, SWCLK, SWDIO · connects to U$4 ATSAMD21G18 / R1 100k

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D3 | U$4.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 5 | D4 | U$4.13 (PA08/I2C/AIN16/SERCOM0+2.0/I2SD1) |
| 1 | EN | R1.2, U2.3 (EN) |
| 3 | SWCLK | U$4.45 (PA30/I10/SECOM1.2/SWCLK) |
| 2 | SWDIO | U$4.46 (PA31/I11/SECOM1.3/SWDIO) |
