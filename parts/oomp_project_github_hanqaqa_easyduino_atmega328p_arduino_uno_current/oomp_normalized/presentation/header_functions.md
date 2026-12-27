# ATmega328P Arduino Uno · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · External input

Vin and ground provide access ahead of the supply chain. Check polarity.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /Vin | D2.2 (A), TP1.1 |
| 2 | GND | A1.29 (GND), A1.6 (GND), A1.7 (GND), C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C8.1, C9.1, C10.2 and 23 more in the pin evidence |

## A1 · Uno expansion

PD0/PD1 also reach the CH340C. PB3 through PB5 share J3. PC0 to PC5 accompany AREF and both regulated rails.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3.3V | C12.1, U4.2 (VO) |
| 2 | +5V | C3.2, C4.2, C11.1, D3.1 (K), J3.2 (Pin_2), L1.1, R1.2, R7.1, U2.4 (VCC), U2.6 (VCC), U3.2 (VO), U4.3 (VI) |
| 5 | +5V | C3.2, C4.2, C11.1, D3.1 (K), J3.2 (Pin_2), L1.1, R1.2, R7.1, U2.4 (VCC), U2.6 (VCC), U3.2 (VO), U4.3 (VI) |
| 30 | /AREF | C7.1, U2.20 (AREF) |
| 23 | /PB0 | U2.12 (PB0) |
| 24 | /PB1 | U2.13 (PB1) |
| 25 | /PB2 | U2.14 (PB2) |
| 26 | /PB3 | J3.4 (Pin_4), U2.15 (PB3) |
| 27 | /PB4 | J3.1 (Pin_1), U2.16 (PB4) |
| 28 | /PB5 | J3.3 (Pin_3), R6.1, U2.17 (PB5) |
| 9 | /PC0 | U2.23 (PC0) |
| 10 | /PC1 | U2.24 (PC1) |
| 11 | /PC2 | U2.25 (PC2) |
| 12 | /PC3 | U2.26 (PC3) |
| 13 | /PC4 | U2.27 (PC4) |
| 31 | /PC4 | U2.27 (PC4) |
| 14 | /PC5 | U2.28 (PC5) |
| 32 | /PC5 | U2.28 (PC5) |
| 3 | /PC6 | C6.2, J3.5 (Pin_5), R4.1, R5.2, U2.29 (~{RESET}/PC6) |
| 15 | /PD0 | U1.2 (TXD), U2.30 (PD0) |
| 16 | /PD1 | U1.3 (RXD), U2.31 (PD1) |
| 17 | /PD2 | U2.32 (PD2) |
| 18 | /PD3 | U2.1 (PD3) |
| 19 | /PD4 | U2.2 (PD4) |
| 20 | /PD5 | U2.9 (PD5) |
| 21 | /PD6 | U2.10 (PD6) |
| 22 | /PD7 | U2.11 (PD7) |
| 29 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2, D1.1 (GND) and 21 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2, D1.1 (GND) and 21 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2, D1.1 (GND) and 21 more in the pin evidence |
| 8 | VCC | C10.1, D2.1 (K), U3.3 (VI) |
| 1 | unconnected-(A1-NC-Pad1) | — |

## J3 · AVR programming

PB3, PB4, PB5 and PC6 reset reach U2 alongside +5V and ground.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | A1.2 (IOREF), A1.5 (+5V), C3.2, C4.2, C11.1, D3.1 (K), L1.1, R1.2, R7.1, U2.4 (VCC), U2.6 (VCC), U3.2 (VO) and 1 more in the pin evidence |
| 4 | /PB3 | A1.26 (D11), U2.15 (PB3) |
| 1 | /PB4 | A1.27 (D12), U2.16 (PB4) |
| 3 | /PB5 | A1.28 (D13), R6.1, U2.17 (PB5) |
| 5 | /PC6 | A1.3 (~{RESET}), C6.2, R4.1, R5.2, U2.29 (~{RESET}/PC6) |
| 6 | GND | A1.29 (GND), A1.6 (GND), A1.7 (GND), C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C8.1, C9.1, C10.2 and 23 more in the pin evidence |
