# ATmega328P Arduino Nano · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## A1 · Nano rows

Expose U1 PD0/1 shared with U3, digital I/O, ADC and AREF, reset and rails. PB3-5 also reach J2 for ISP.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | +3.3V | C3.1, U3.6 (VDD) |
| 27 | +5V | C5.1, C6.1, C7.2, C12.1, D2.1 (K), J2.2 (Pin_2), R3.1, R7.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC), U2.2 (VO) |
| 25 | /ADC6 | U1.19 (ADC6) |
| 26 | /ADC7 | U1.22 (ADC7) |
| 18 | /AREF | C8.1, U1.20 (AREF) |
| 11 | /PB0 | U1.12 (PB0) |
| 12 | /PB1 | U1.13 (PB1) |
| 13 | /PB2 | U1.14 (PB2) |
| 14 | /PB3 | J2.4 (Pin_4), U1.15 (PB3) |
| 15 | /PB4 | J2.1 (Pin_1), U1.16 (PB4) |
| 16 | /PB5 | J2.3 (Pin_3), R6.2, U1.17 (PB5) |
| 19 | /PC0 | U1.23 (PC0) |
| 20 | /PC1 | U1.24 (PC1) |
| 21 | /PC2 | U1.25 (PC2) |
| 22 | /PC3 | U1.26 (PC3) |
| 23 | /PC4 | U1.27 (PC4) |
| 24 | /PC5 | U1.28 (PC5) |
| 28 | /PC6 | C4.2, J2.5 (Pin_5), R4.1, R5.1, U1.29 (~{RESET}/PC6) |
| 3 | /PC6 | C4.2, J2.5 (Pin_5), R4.1, R5.1, U1.29 (~{RESET}/PC6) |
| 2 | /PD0 | U1.30 (PD0), U3.26 (TXD) |
| 1 | /PD1 | U1.31 (PD1), U3.25 (RXD) |
| 5 | /PD2 | U1.32 (PD2) |
| 6 | /PD3 | U1.1 (PD3) |
| 7 | /PD4 | U1.2 (PD4) |
| 8 | /PD5 | U1.9 (PD5) |
| 9 | /PD6 | U1.10 (PD6) |
| 10 | /PD7 | U1.11 (PD7) |
| 29 | GND | C1.2, C2.2, C3.2, C5.2, C6.2, C7.1, C8.2, C9.1, C10.2, C11.2, C12.2, D1.1 (K) and 18 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C5.2, C6.2, C7.1, C8.2, C9.1, C10.2, C11.2, C12.2, D1.1 (K) and 18 more in the pin evidence |
| 30 | VCC | C11.1, U2.3 (VI) |

## J2 · AVR programming

MISO, MOSI and SCK plus reset, +5V and ground reach U1 for in-system programming.

[Highlight B19](functional_blocks.html#B19) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | A1.27 (+5V), C5.1, C6.1, C7.2, C12.1, D2.1 (K), R3.1, R7.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC), U2.2 (VO) |
| 4 | /PB3 | A1.14 (D11), U1.15 (PB3) |
| 1 | /PB4 | A1.15 (D12), U1.16 (PB4) |
| 3 | /PB5 | A1.16 (D13), R6.2, U1.17 (PB5) |
| 5 | /PC6 | A1.28 (~{RESET}), A1.3 (~{RESET}), C4.2, R4.1, R5.1, U1.29 (~{RESET}/PC6) |
| 6 | GND | A1.29 (GND), A1.4 (GND), C1.2, C2.2, C3.2, C5.2, C6.2, C7.1, C8.2, C9.1, C10.2, C11.2 and 19 more in the pin evidence |
