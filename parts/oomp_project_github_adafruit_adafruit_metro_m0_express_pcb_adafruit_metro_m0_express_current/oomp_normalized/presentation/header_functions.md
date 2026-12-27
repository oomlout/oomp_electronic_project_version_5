# Adafruit Metro M0 Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## AD0 · Analog inputs

Six analog-labelled contacts from the controller, numbered 0 to 5.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U$1.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 2 | A1 | U$1.7 (PB08/I8/AIN2/SERCOM4.0) |
| 3 | A2 | U$1.8 (PB09/I9/AIN3/SERCOM4.1) |
| 4 | A3 | U$1.9 (PA04/EINT4/VREFB/AIN4/SERCOM0.0) |
| 5 | A4 | U$1.10 (PA05/EINT5/AIN5/SERCOM0.1) |
| 6 | A5 | U$1.47 (PB02/I2/AIN10/SERCOM5.0) |

## IOL0 · Lower digital I/O

D0, D1, D2, D3, D4, D5, D6, D7 reach the controller.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | U$1.16 (PA11/I11/AIN19/SERCOM0+2.3/I2SF0) |
| 7 | D1 | U$1.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 6 | D2 | U$1.23 (PA14/I14/SERCOM2+4.2) |
| 5 | D3 | U$1.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 4 | D4 | U$1.13 (PA08/I2C/AIN16/SERCOM0+2.0/I2SD1) |
| 3 | D5 | U$1.24 (PA15/I15/SERCOM3+4.3) |
| 2 | D6 | U$1.29 (PA20/I4/SERCOM3+5.2/I2SSC) |
| 1 | D7 | U$1.30 (PA21/I5/SERCOM3+5.3/I2SFS0) |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C2.2, ICSP0.2, PC2.+, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | 3.3V | C3.2, C6.2, C9.2, C13.1, C14.2, FB1.1 (P$1), IC3.5 (VCC), LED1.2 (VDD), ON0.A, R1.4 (1), R4.2, R5.2 and 10 more in the pin evidence |
| 4 | 3.3V | C3.2, C6.2, C9.2, C13.1, C14.2, FB1.1 (P$1), IC3.5 (VCC), LED1.2 (VDD), ON0.A, R1.4 (1), R4.2, R5.2 and 10 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.1, C4.1, C5.2, C6.1, C7.2, C8.1, C9.1, C10.1, C11.1, C12.2 and 28 more in the pin evidence |
| 7 | GND | C1.2, C2.1, C3.1, C4.1, C5.2, C6.1, C7.2, C8.1, C9.1, C10.1, C11.1, C12.2 and 28 more in the pin evidence |
| 8 | VIN | C12.1, PC1.+, R1.1, T2.1 (D), U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |
| 3 | ~{RESET} | ICSP0.5, R3.1, RESET0.B (S), RESET0.B' (S1), X2.10 (NRESET) |

## IOH0 · Upper digital I/O

SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | C4.2, U$1.4 (PA03/EINT3/VREFA/AIN1) |
| 10 | D8 | U$1.11 (PA06/EINT6/AIN6/SERCOM0.2) |
| 9 | D9 | U$1.12 (PA07/I7/AIN7/SERCOM0.3/I2SD0) |
| 8 | D10 | U$1.27 (PA18/I2/SERCOM1+3.2) |
| 7 | D11 | U$1.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 6 | D12 | U$1.28 (PA19/I3/SERCOM1+3.3/I2SD0) |
| 5 | D13 | R2.8 (2), U$1.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 4 | GND | C1.2, C2.1, C3.1, C4.1, C5.2, C6.1, C7.2, C8.1, C9.1, C10.1, C11.1, C12.2 and 29 more in the pin evidence |
| 1 | SCL | U$1.32 (PA23/I2C/I7/SERCOM3+5.1/SOF) |
| 2 | SDA | U$1.31 (PA22/I2C/I6/SERCOM3+5.0) |

## X2 · SWD programming

Clock shares NEOPIX and data shares RXLED. Reset, 3.3V and ground reach the controller.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.2, C6.2, C9.2, C13.1, C14.2, FB1.1 (P$1), IC3.5 (VCC), LED1.2 (VDD), ON0.A, POWER0.2, POWER0.4, R1.4 (1) and 11 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.1, C4.1, C5.2, C6.1, C7.2, C8.1, C9.1, C10.1, C11.1, C12.2 and 28 more in the pin evidence |
| 5 | GND | C1.2, C2.1, C3.1, C4.1, C5.2, C6.1, C7.2, C8.1, C9.1, C10.1, C11.1, C12.2 and 28 more in the pin evidence |
| 4 | NEOPIX/SWCLK | LED1.1 (DI), R4.1, TP1.P$1, U$1.45 (PA30/I10/SECOM1.2/SWCLK) |
| 2 | RXLED/SWDIO | R2.7 (2), TP2.P$1, U$1.46 (PA31/I11/SECOM1.3/SWDIO) |
| 9 | unconnected-(X2-GNDDETECT-Pad9) | — |
| 7 | unconnected-(X2-KEY-Pad7) | — |
| 6 | unconnected-(X2-SWO-Pad6) | — |
| 8 | unconnected-(X2-TDI-Pad8) | — |
| 10 | ~{RESET} | ICSP0.5, POWER0.3, R3.1, RESET0.B (S), RESET0.B' (S1) |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 6 | GND | C1.2, C2.1, C3.1, C4.1, C5.2, C6.1, C7.2, C8.1, C9.1, C10.1, C11.1, C12.2 and 29 more in the pin evidence |
| 1 | MISO | U$1.21 (PA12/I12/I2C/SERCOM2+4.0) |
| 4 | MOSI | U$1.19 (PB10/I10/SERCOM4.2/I2SMC) |
| 3 | SCK | U$1.20 (PB11/I11/SERCOM4.3/I2SCL) |
| 5 | ~{RESET} | POWER0.3, R3.1, RESET0.B (S), RESET0.B' (S1), X2.10 (NRESET) |

## JP1 · Switch control

Switch contact shared with the T2 gate in the VIN path.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(SW1-P) | R7.1, SW1.B (P), T2.3 (G) |
