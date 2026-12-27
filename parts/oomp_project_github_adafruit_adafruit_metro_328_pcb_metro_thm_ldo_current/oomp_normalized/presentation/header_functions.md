# Metro THM+LDO · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## AD0 · Analog inputs

AD4/SDA and AD5/SCL also reach IOH0. AD0 to AD3 reach ZU4.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AD0 | ZU4.23 ((ADC0)PC0)) |
| 2 | AD1 | ZU4.24 ((ADC1)PC1) |
| 3 | AD2 | ZU4.25 ((ADC2)PC2) |
| 4 | AD3 | ZU4.26 ((ADC3)PC3) |
| 5 | AD4/SDA | IOH0.2, ZU4.27 ((ADC4)PC4) |
| 6 | AD5/SCL | IOH0.1, ZU4.28 ((ADC5)PC5) |

## IOL0 · Lower digital I/O

IO0 and IO1 carry serial signals to the USB bridge. IO2 to IO7 reach ZU4.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | IO0 | R11.1, ZU4.30 ((RXD)PD0) |
| 7 | IO1 | R12.1, ZU4.31 ((TXD)PD1) |
| 6 | IO2 | ZU4.32 ((INT0)PD2) |
| 5 | IO3 | ZU4.1 ((INT1)PD3) |
| 4 | IO4 | ZU4.2 ((T0)PD4) |
| 3 | IO5 | ZU4.9 ((T1)PD5) |
| 2 | IO6 | ZU4.10 ((AIN0)PD6) |
| 1 | IO7 | ZU4.11 ((AIN1)PD7) |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.2, ON0.A, PC2.+, T1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}), U5.8 (V+), VSELECT0.3 |
| 5 | +5V | C2.2, ON0.A, PC2.+, T1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}), U5.8 (V+), VSELECT0.3 |
| 4 | 3.3V | C3.2, C9.1, C13.1, R15.2, U2.5 (OUT), U4.P$11 (RESET#), U4.P$20 (VCCIO), U5.2 (-IN), VSELECT0.1 |
| 6 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2, C15.2 and 29 more in the pin evidence |
| 7 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2, C15.2 and 29 more in the pin evidence |
| 3 | RESET | C5.2, D2.A, ICSP0.5, R8.1, RESET-EN0.1, RESET-EN0.2, RESET0.B (S), RESET0.B' (S1), ZU4.29 (RESET) |
| 8 | VIN | C12.1, PC1.+, R13.2, T2.1 (D), U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |

## IOH0 · Upper digital I/O

AD4/SDA and AD5/SCL share AD0. SS, SCK, MOSI and MISO reach ZU4.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AD4/SDA | AD0.5, ZU4.27 ((ADC4)PC4) |
| 1 | AD5/SCL | AD0.6, ZU4.28 ((ADC5)PC5) |
| 3 | AREF | C4.2, ZU4.20 (AREF) |
| 4 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2, C15.2 and 30 more in the pin evidence |
| 10 | IO8 | ZU4.12 ((ICP)PB0) |
| 9 | IO9 | ZU4.13 ((OC1)PB1) |
| 6 | MISO | ICSP0.1, ZU4.16 ((MISO)PB4) |
| 7 | MOSI | ICSP0.4, ZU4.15 ((MOSI)PB3) |
| 5 | SCK | ICSP0.3, R9.2, ZU4.17 ((SCK)PB5) |
| 8 | SS | ZU4.14 ((SS)PB2) |

## ICSP0 · AVR programming

MISO, MOSI, SCK and reset reach ZU4 with VCCIO and ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2, C15.2 and 30 more in the pin evidence |
| 1 | MISO | IOH0.6, ZU4.16 ((MISO)PB4) |
| 4 | MOSI | IOH0.7, ZU4.15 ((MOSI)PB3) |
| 5 | RESET | C5.2, D2.A, POWER0.3, R8.1, RESET-EN0.1, RESET-EN0.2, RESET0.B (S), RESET0.B' (S1), ZU4.29 (RESET) |
| 3 | SCK | IOH0.5, R9.2, ZU4.17 ((SCK)PB5) |
| 2 | VCCIO | C6.2, D2.C, FB1.1 (P$1), R8.2, VSELECT0.2, ZU4.4 (VCC) |

## JP1 · Switch control

Switch contact shared with the T2 gate in the VIN path.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(ON/OFF0B-P) | ON/OFF0.P2 (P), R7.1, T2.3 (G) |
