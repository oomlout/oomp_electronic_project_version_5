# Adafruit Grand Central M4 Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## ANALOGH0 · Analog row

U$1 analog channels A8-15 are available here.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A8 | U$1.12 (PB05/I5/AIN1/7/PTC) |
| 2 | A9 | U$1.17 (PB06/I6/AIN1.8/PTC) |
| 3 | A10 | U$1.18 (PB07/I7/AIN1.9/PTC) |
| 4 | A11 | U$1.19 (PB08/I8/AIN0.2+1.0/SERCOM4.0/TC4.0/PTC) |
| 5 | A12 | U$1.20 (PB09/I9/AIN0.3+1.1/SERCOM4.1/TC4.0/PTC) |
| 6 | A13 | U$1.21 (PA04/I4/VREFB/AIN0.4/SERCOM0.1/TC0.0/PTC) |
| 7 | A14 | U$1.23 (PA06/I6/VREFC/AIN0.6/SERCOM0.1/TC1.0/PTC) |
| 8 | A15 | U$1.24 (PA07/I7/AIN0.7/SERCOM0.1/TC1.1/PTC) |

## ANALOGL0 · Analog row

U$1 analog channels A0-7 are available here.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U$1.9 (PA02/I2/AIN0.0/VOUT0) |
| 2 | A1 | U$1.22 (PA05/I5/AIN0.5/VOUT1/SERCOM0.2/TC0.1) |
| 3 | A2 | U$1.128 (PB03/I3/AIN0.15/SERCOM5.1/TC6.1/PTC) |
| 4 | A3 | U$1.3 (PC00/I1/ADC1.10) |
| 5 | A4 | U$1.4 (PC01/I1/ADC1.11) |
| 6 | A5 | U$1.7 (PC02/I2/ADC1.4) |
| 7 | A6 | U$1.8 (PC03/I3/ADC1.5) |
| 8 | A7 | U$1.11 (PB04/I4/AIN1.6/PTC) |

## IOL0 · Low digital row

U$1 D0-7 are broken out independently from the three labelled UART pairs.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | U$1.101 (PB25/SERCOM0.1+2.0/QDI.2) |
| 7 | D1 | U$1.100 (PB24/I8/SERCOM0.0+2.1/QDI.1) |
| 6 | D2 | U$1.72 (PC18/I2/SERCOM6.2+0.2/TCC0.2/QDI.2) |
| 5 | D3 | U$1.73 (PC19/I3/SERCOM6+0.3/TCC0.3) |
| 4 | D4 | U$1.74 (PC20/I4/TCC0.4/SDHC1.SDCD) |
| 3 | D5 | U$1.75 (PC21/I5/TCC0.5/SDHC1.SDWP) |
| 2 | D6 | U$1.80 (PD20/I10/SERCOM1+3.2/TCC1.0/SDHC1.SDCD) |
| 1 | D7 | U$1.81 (PD21/I11/SERCOM1+3.3/TCC1.1/SDHC1.SDWP) |

## POWER0 · Power row

VIN, +5V, 3.3V and ground connect to the regulator stages. Reset reaches U$1. One contact is open.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C2.2, ICSP0.2, JP2.1, JP2.2, PC2.+, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | 3.3V | C3.2, C6.2, C13.1, IC3.5 (VCC), LED1.2 (VDD), ON0.A, R1.4 (1), R4.2, R5.2, RXLED0.A, SJ1.1, TXLED0.A and 31 more in the pin evidence |
| 4 | 3.3V | C3.2, C6.2, C13.1, IC3.5 (VCC), LED1.2 (VDD), ON0.A, R1.4 (1), R4.2, R5.2, RXLED0.A, SJ1.1, TXLED0.A and 31 more in the pin evidence |
| 6 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, IOH0.4, JP2.35, JP2.36 and 52 more in the pin evidence |
| 7 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, IOH0.4, JP2.35, JP2.36 and 52 more in the pin evidence |
| 8 | VIN | C12.1, PC1.+, R1.1, T2.1 (D), U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |
| 3 | ~{RESET} | ICSP0.5, RESET0.B (S), RESET0.B' (S1), X2.10 (NRESET), C17.2, R3.2, U$1.114 (~{RESET}) |

## UART0 · Serial expansion

Three U$1 UART TX/RX pairs with SCL/SDA also on IOH0.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | SCL | IOH0.1, U$1.87 (PB21/SERCOM3.1+7.0/TCC1.3) |
| 7 | SDA | IOH0.2, U$1.86 (PB20/I4/SERCOM3.0+7.1/TCC1.2/QDI.2) |
| 6 | UART1_RX | U$1.42 (PB13/I13/SERCOM4.1/I2SMCK1/TC4.1+TCC3.1+0.1/PTC) |
| 5 | UART1_TX | U$1.41 (PB12/I12/SERCOM4.0/I2SCK1/TC4.0+TCC3.0+0.1/PTC) |
| 4 | UART2_RX | U$1.77 (PC23/I7/SERCOM1.1+3.0/TCC0.7) |
| 3 | UART2_TX | U$1.76 (PC22/I6/SERCOM1.0+3.1/TCC0.6) |
| 2 | UART3_RX | U$1.83 (PB17/SERCOM5.1/I2SMCK0/TC6.1+TCC3.1+0.5) |
| 1 | UART3_TX | U$1.82 (PB16/I0/SERCOM5.0/I2SCK0/TC6.0+TCC3.0+0.4) |

## IOH0 · High digital row

D8-13, SCL/SDA and AREF with ground. D13 also drives L0 via R2.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | C4.1, SJ1.2, U$1.10 (PA03/I3/VREFA/AIN0.1) |
| 10 | D8 | U$1.84 (PB18/I2/SERCOM5+7.2/TCC1.0+QDI.0) |
| 9 | D9 | U$1.127 (PB02/I2/AIN0.14/SERCOM5.0/TC6.0+TCC2.2/PTC) |
| 8 | D10 | U$1.98 (PB22/I6/SERCOM1+5.2/TC7.0/QDI.2) |
| 7 | D11 | U$1.99 (PB23/I7/SERCOM1+5.3/TC7.1/QDI.0) |
| 6 | D12 | U$1.125 (PB00/I0/AIN0.12/SERCOM5.2/TC7.0/PTC) |
| 5 | D13 | R2.8 (2), U$1.126 (PB01/I1/AIN0.13/SERCOM5.3/TC7.1/PTC) |
| 4 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, JP2.35, JP2.36, L0.C and 53 more in the pin evidence |
| 1 | SCL | UART0.8, U$1.87 (PB21/SERCOM3.1+7.0/TCC1.3) |
| 2 | SDA | UART0.7, U$1.86 (PB20/I4/SERCOM3.0+7.1/TCC1.2/QDI.2) |

## ICSP0 · SPI row

U$1 SCK, MISO and MOSI shared with JP2 plus reset, +5V and ground. AVR programming is unconfirmed.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.2, JP2.1, JP2.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 6 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), IOH0.4, JP2.35, JP2.36, L0.C and 53 more in the pin evidence |
| 1 | MISO | JP2.31, U$1.50 (PD11/I6/SERCOM7+6.3/TCC0.4) |
| 4 | MOSI | JP2.32, U$1.47 (PD08/I3/SERCOM7.0+6.1/TCC0.1) |
| 3 | SCK | JP2.33, U$1.48 (PD09/I4/SERCOM7.1+6.0/TCC0.2) |
| 5 | ~{RESET} | POWER0.3, RESET0.B (S), RESET0.B' (S1), X2.10 (NRESET), C17.2, R3.2, U$1.114 (~{RESET}) |

## JP1 · Power switch

Single PWR_SWITCH contact shared by SW1 and the gate of T2.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWR_SWITCH | R7.1, SW1.B (P), T2.3 (G) |

## JP2 · Parallel expansion

U$1 PCC_D0-13 with clocks and enables, SCL_1/SDA_1, SPI and SS, D22/23 and D44-49 plus +5V and ground.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C2.2, ICSP0.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | +5V | C2.2, ICSP0.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 3 | D22 | U$1.51 (PD12/I7/TCC0.5) |
| 4 | D23 | U$1.63 (PA15/I15/SERCOM2+4.3/TC3.1+TCC2.1+1.3) |
| 25 | D44 | U$1.55 (PC11/I11/SERCOM6+7.3/TCC0.1+1.5) |
| 26 | D45 | U$1.52 (PC10/I10/SERCOM6.2+7.2/TCC0.0+1.4) |
| 27 | D46 | U$1.29 (PC06/I6/SERCOM6.2/SDHC0.SDCD) |
| 28 | D47 | U$1.30 (PC07/I9/SERCOM6.3/SDHC0.SDWP) |
| 29 | D48 | U$1.27 (PC04/I4/SERCOM6.0/TCC0.0) |
| 30 | D49 | U$1.28 (PC05/I5/SERCOM6.0/TCC0.0) |
| 35 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, IOH0.4, L0.C, LED1.4 (GND) and 52 more in the pin evidence |
| 36 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, IOH0.4, L0.C, LED1.4 (GND) and 52 more in the pin evidence |
| 31 | MISO | ICSP0.1, U$1.50 (PD11/I6/SERCOM7+6.3/TCC0.4) |
| 32 | MOSI | ICSP0.4, U$1.47 (PD08/I3/SERCOM7.0+6.1/TCC0.1) |
| 9 | PCC_CLK | U$1.62 (PA14/I14/SERCOM2+4.2/TC3.0+TCC2.0+1.2) |
| 18 | PCC_D0 | U$1.66 (PA16/I2C/I0/SERCOM1.0+3.1/TC2.0+TCC1.0+0.4/PTC) |
| 17 | PCC_D1 | U$1.67 (PA17/I2C/I1/SERCOM1.1+3.0/TC2.1+TCC1.1+0.5/PTC) |
| 16 | PCC_D2 | U$1.68 (PA18/I2/SERCOM1+3.2/TC3.0+TCC1.2+0.6/PTC) |
| 15 | PCC_D3 | U$1.69 (PA19/I3/SERCOM1+3.3/TC3.1+TCC1.3+0.7/PTC) |
| 14 | PCC_D4 | U$1.88 (PA20/I4/SERCOM3+5.2/I2SFS0/TC7.0+TCC1.4+0.0/PTC) |
| 13 | PCC_D5 | U$1.89 (PA21/I5/SERCOM3+5.3/I2SDO/TC7.1+TCC1.5+0.1/PTC) |
| 12 | PCC_D6 | U$1.92 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI/TC4.0+TCC1.6+0.2/PTC) |
| 11 | PCC_D7 | U$1.93 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1/TC4.1+TCC1.7+0.3/PTC) |
| 20 | PCC_D8 | U$1.43 (PB14/I14/SERCOM4.2/PCC8/TC5.0+TCC4.0+0.2/PTC) |
| 19 | PCC_D9 | U$1.44 (PB15/I15/SERCOM4.3/PCC9/TC5.1/TCC4.1+0.3/PTC) |
| 22 | PCC_D10 | U$1.56 (PC12/I12/SERCOM7.0+6.1/TCC0.2+1.6) |
| 21 | PCC_D11 | U$1.57 (PC13/I13/SERCOM7.1+6.0/TCC0.3+1.7) |
| 24 | PCC_D12 | U$1.58 (PC14/I14/SERCOM7+6.2/TCC0.4+1.0) |
| 23 | PCC_D13 | U$1.59 (PC15/I15/SERCOM7+6.3/TCC0.5+1.1) |
| 7 | PCC_DEN1 | U$1.60 (PA12/I12/I2C/SERCOM2.0+4.1/TC2.0+TCC0.7+1.3) |
| 8 | PCC_DEN2 | U$1.61 (PA13/I13/I2C/SERCOM2.1+4.0/TC2.1+TCC0.7+1.3) |
| 10 | PCC_XCLK | U$1.85 (PB19/I3/SERCOM5+7.3/CC1.1/QDI.1) |
| 33 | SCK | ICSP0.3, U$1.48 (PD09/I4/SERCOM7.1+6.0/TCC0.2) |
| 5 | SCL_1 | U$1.71 (PC17/I1/SERCOM6.1+0.0/TCC0.1/QDI.1) |
| 6 | SDA_1 | U$1.70 (PC16/I0/SERCOM6.0+0.1/TCC0/QDI.0) |
| 34 | SS | U$1.49 (PD10/I5/SERCOM7+6.2/TCC0.3) |

## X2 · SWD programming

Access SAMD51PXXA U$1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.2, C6.2, C13.1, IC3.5 (VCC), LED1.2 (VDD), ON0.A, POWER0.2, POWER0.4, R1.4 (1), R4.2, R5.2, RXLED0.A and 32 more in the pin evidence |
| 3 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, IOH0.4, JP2.35, JP2.36 and 52 more in the pin evidence |
| 5 | GND | C2.1, C3.1, C4.2, C6.1, C12.2, C13.2, GROUND1.2, IC3.3 (GND), ICSP0.6, IOH0.4, JP2.35, JP2.36 and 52 more in the pin evidence |
| 4 | SWCLK | R4.1, U$1.119 (PA30/I14/SERCOM1.2/SWCLK) |
| 2 | SWDIO | U$1.120 (PA31/I15/SERCOM1.3/SWDIO) |
| 6 | SWO | U$1.121 (PB30/I14/SERCOM5.1/TC0.0+TCC4.0+0.6/SWO) |
| 9 | unconnected-(X2-GNDDETECT-Pad9) | — |
| 7 | unconnected-(X2-KEY-Pad7) | — |
| 8 | unconnected-(X2-TDI-Pad8) | — |
| 10 | ~{RESET} | ICSP0.5, POWER0.3, RESET0.B (S), RESET0.B' (S1), C17.2, R3.2, U$1.114 (~{RESET}) |
