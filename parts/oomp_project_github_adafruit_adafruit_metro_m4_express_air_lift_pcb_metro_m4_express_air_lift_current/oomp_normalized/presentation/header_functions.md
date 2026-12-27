# Metro M4 Express Air Lift · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## AD0 · Analog inputs

Six analog-labelled contacts from the controller, numbered 0 to 5.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U$1.3 (PA02/EINT2/AIN0/VOUT0) |
| 2 | A1 | U$1.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 3 | A2 | U$1.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 4 | A3 | U$1.61 (PB00/I0/AIN12/SERCOM5.2) |
| 5 | A4 | U$1.11 (PB08/I8/AIN2/SERCOM4.0) |
| 6 | A5 | U$1.12 (PB09/I9/AIN3/SERCOM4.1) |

## IOL0 · Lower digital I/O

D0, D1, D2, D3, D4, D5, D6, D7 reach the controller.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | U$1.44 (PA23/I2C/I7/SERCOM3.1+5.0/SOF/I2SFS1) |
| 7 | D1 | U$1.43 (PA22/I2C/16/SERCOM3.0+5.1/I2SDI) |
| 6 | D2 | U$1.40 (PB17/SERCOM5.1/I2SMCK0) |
| 5 | D3 | U$1.39 (PB16/I0/SERCOM5.0/I2SCK0) |
| 4 | D4 | U$1.26 (PB13/I13/SERCOM4.1/I2SMCK1) |
| 3 | D5 | U$1.27 (PB14/I14/SERCOM4.2/PCC8) |
| 2 | D6 | U$1.28 (PB15/I15/SERCOM4.3/PCC9) |
| 1 | D7 | U$1.25 (PB12/I12/SERCOM4.0/I2SCK1) |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C2.2, ICSP0.2, PC2.+, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | 3.3V | C3.2, C6.2, C10.2, C11.2, C13.1, C14.2, C15.2, C16.2, C18.1, C19.1, C20.1, ECC1.8 (VCC) and 23 more in the pin evidence |
| 4 | 3.3V | C3.2, C6.2, C10.2, C11.2, C13.1, C14.2, C15.2, C16.2, C18.1, C19.1, C20.1, ECC1.8 (VCC) and 23 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.2, C8.1, C9.2, C10.1, C11.1, C12.2 and 42 more in the pin evidence |
| 7 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.2, C8.1, C9.2, C10.1, C11.1, C12.2 and 42 more in the pin evidence |
| 8 | VIN | C12.1, PC1.+, R1.1, T2.1 (D), U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |
| 3 | ~{RESET} | C17.2, ICSP0.5, R10.8 (2), RESET0.B (S), RESET0.B' (S1), U$1.52 (~{RESET}), X2.10 (NRESET) |

## IOH0 · Upper digital I/O

SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | C4.1, SJ1.2, U$1.4 (PA03/I3/VREFA/AIN1) |
| 10 | D8 | U$1.42 (PA21/I5/SERCOM3+5.3/I2SDO) |
| 9 | D9 | U$1.41 (PA20/I4/SERCOM3+5.2/I2SFS0) |
| 8 | D10 | U$1.37 (PA18/I2/SERCOM1+3.2) |
| 7 | D11 | U$1.38 (PA19/I3/SERCOM1+3.3) |
| 6 | D12 | U$1.36 (PA17/I2C/I1/SERCOM1.1+3.0) |
| 5 | D13 | R2.8 (2), U$1.35 (PA16/I2C/I0/SERCOM1.0+3.1) |
| 4 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.2, C8.1, C9.2, C10.1, C11.1, C12.2 and 43 more in the pin evidence |
| 1 | SCL | ECC1.6 (SCL), R10.5 (2), U$1.64 (PB03/I3/AIN15/SERCOM5.1) |
| 2 | SDA | ECC1.5 (SDA), R10.6 (2), U$1.63 (PB02/I2/AIN14/SERCOM5.0) |

## X2 · SWD programming

SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.2, C6.2, C10.2, C11.2, C13.1, C14.2, C15.2, C16.2, C18.1, C19.1, C20.1, ECC1.8 (VCC) and 24 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.2, C8.1, C9.2, C10.1, C11.1, C12.2 and 42 more in the pin evidence |
| 5 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.2, C8.1, C9.2, C10.1, C11.1, C12.2 and 42 more in the pin evidence |
| 4 | SWCLK | R4.1, U$1.57 (PA30/I14/SERCOM1.2/SWCLK) |
| 2 | SWDIO | U$1.58 (PA31/I15/SERCOM1.3/SWDIO) |
| 6 | SWO | U$1.59 (PB30/I14/SERCOM5.1/SWO) |
| 9 | unconnected-(X2-GNDDETECT-Pad9) | — |
| 7 | unconnected-(X2-KEY-Pad7) | — |
| 8 | unconnected-(X2-TDI-Pad8) | — |
| 10 | ~{RESET} | C17.2, ICSP0.5, POWER0.3, R10.8 (2), RESET0.B (S), RESET0.B' (S1), U$1.52 (~{RESET}) |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 6 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.2, C8.1, C9.2, C10.1, C11.1, C12.2 and 43 more in the pin evidence |
| 1 | MISO | IC1.4 (Y), U$1.31 (PA14/I14/SERCOM2+4.2) |
| 4 | MOSI | U$1.29 (PA12/I12/I2C/SERCOM2.0+4.1), X6.13 (IO14/A2_6) |
| 3 | SCK | U$1.30 (PA13/I13/I2C/SERCOM2.1+4.0), X6.30 (IO18) |
| 5 | ~{RESET} | C17.2, POWER0.3, R10.8 (2), RESET0.B (S), RESET0.B' (S1), U$1.52 (~{RESET}), X2.10 (NRESET) |

## JP1 · Switch control

Switch contact shared with the T2 gate in the VIN path.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWR_SWITCH | R7.1, SW1.B (P), T2.3 (G) |
