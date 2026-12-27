# Adafruit Itsy Bitsy M4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.

## JP2 · I²C access + UART serial

Exposes D5_5V, D7, D9, D10, D11, D12, D13 and more · connects to IC2 ATSAMD51G_TQFN48 / IC1 74HCT1G125DBV

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5_5V | IC1.4 (O) |
| 9 | D7 | IC2.27 (PA18/I2/SERCOM1+3.2) |
| 8 | D9 | IC2.28 (PA19/I3/SERCOM1+3.3) |
| 7 | D10 | IC2.29 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 6 | D11 | IC2.30 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 5 | D12 | IC2.32 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1) |
| 4 | D13 | IC2.31 (PA22/I2C/I6/SERCOM3.0+5.1/I2SDI), R7.1 |
| 2 | GND | C1.1, C5.2, C6.2, C7.2, C8.2, C9.2, C14.2, IC1.1 (OE), IC1.3 (GND), IC2.18 (GND), IC2.35 (GND), IC2.42 (GND) and 15 more in the pin evidence |
| 14 | RX_D0 | IC2.25 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 11 | SCL | IC2.22 (PA13/I13/I2C/SERCOM2.1+4.0) |
| 12 | SDA | IC2.21 (PA12/I12/I2C/SERCOM2.0+4.1) |
| 13 | TX_D1 | IC2.26 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 1 | VBAT | D1.A |
| 3 | VBUS | D2.A, X3.VBUS |

## JP4 · SPI access

Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to IC2 ATSAMD51G_TQFN48 / SW1 SPST_TACT-KMR2

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | +3V3 | C5.1, C7.1, C8.1, IC2.17 (VDDIO), IC2.36 (VDDIO), IC2.44 (VDDIO), IC2.6 (VDDA), L2.3 (VDD), R2.1, R3.2, R4.1, SJ1.2 and 2 more in the pin evidence |
| 10 | A0 | IC2.3 (PA02/EINT2/AIN0/VOUT0) |
| 9 | A1 | IC2.10 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 8 | A2 | IC2.7 (PB08/I8/AIN2/SERCOM4.0) |
| 7 | A3 | IC2.8 (PB09/I9/AIN3/SERCOM4.1) |
| 6 | A4 | IC2.9 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 5 | A5 | IC2.11 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 12 | AREF | C14.1, IC2.4 (PA03/I3/VREFA/AIN1), SJ1.1 |
| 1 | D2 | IC2.12 (PA07/I7/AIN7/SERCOM0.3) |
| 2 | MISO | IC2.38 (PB23/I7/SERCOM1+5.3) |
| 3 | MOSI | IC2.1 (PA00/EINT0/SERCOM1.0) |
| 4 | SCK | IC2.2 (PA01/EINT1/SERCOM1.1) |
| 11 | VHI | C6.1, D1.C, D2.C, IC1.5 (VCC), R1.1, U2.1 (IN) |
| 14 | ~{RESET} | C1.2, IC2.40 (/RESET), R4.2, SW1.1 (P), SW1.3 (P1) |

## JP1 · SWD debug

Connect a debugger to clock and data · Exposes D3, D4, EN, SWCLK, SWDIO · connects to IC2 ATSAMD51G_TQFN48 / R1 100k

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D3 | IC2.37 (PB22/I6/SERCOM1+5.2) |
| 5 | D4 | IC2.23 (PA14/I14/SERCOM2+4.2) |
| 1 | EN | R1.2, U2.3 (EN) |
| 3 | SWCLK | IC2.45 (PA30/I14/SECOM1.2/SWCLK), R3.1 |
| 2 | SWDIO | IC2.46 (PA31/I15/SECOM1.3/SWDIO) |
