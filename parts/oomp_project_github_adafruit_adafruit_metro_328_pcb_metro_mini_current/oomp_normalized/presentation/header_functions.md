# Metro Mini · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## AD0 · I²C access

Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U2 ATMEGA328P

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AD0 | U2.23 ((ADC0)PC0) |
| 2 | AD1 | U2.24 ((ADC1)PC1) |
| 3 | AD2 | U2.25 ((ADC2)PC2) |
| 4 | AD3 | U2.26 ((ADC3)PC3) |
| 5 | AD4/SDA | U2.27 ((ADC4)PC4) |
| 6 | AD5/SCL | U2.28 ((ADC5)PC5) |

## AD1 · SPI access

Access the synchronous serial bus · Exposes IO8, IO9, MISO, MOSI, SCK, SS · connects to U2 ATMEGA328P

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IO8 | U2.12 ((ICP)PB0) |
| 2 | IO9 | U2.13 ((OC1)PB1) |
| 5 | MISO | U2.16 ((MISO)PB4) |
| 4 | MOSI | U2.15 ((MOSI)PB3) |
| 6 | SCK | L0.A, U2.17 ((SCK)PB5) |
| 3 | SS | U2.14 ((SS)PB2) |

## IOL0 · Digital I/O and serial

IO0 reaches RXD through R11. TXD and IO2 to IO7 are also exposed.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | IO0 | R11.1, U2.30 ((RXD)PD0) |
| 6 | IO2 | U2.32 ((INT0)PD2) |
| 5 | IO3 | U2.1 ((INT1)PD3) |
| 4 | IO4 | U2.2 ((TO)PD4) |
| 3 | IO5 | U2.9 ((T1)PD5) |
| 2 | IO6 | U2.10 ((AIN0)PD6) |
| 1 | IO7 | U2.11 ((AIN1)PD7) |
| 7 | TXD | U2.31 ((TXD)PD1), U3.20 (RXD) |

## POWER1 · Control and status

Use the control or status pins · Exposes +5V, 3.3V, AREF, GND, RESET, VBUS, VIN · connects to U2 ATMEGA328P / RESET0 KMR2

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C2.2, D3.C, D4.A, D5.A, ON0.A, U1.5 (OUT), U3.8 (VBUS), U4.1 (IN), U4.3 (EN), VSELECT0.3 |
| 3 | 3.3V | C3.2, C8.1, U3.5 (VIO), U3.6 (VDD), U3.7 (REGIN), U4.5 (OUT), VSELECT0.1 |
| 8 | AREF | C4.2, U2.20 (AREF) |
| 5 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C8.2, C10.1, C12.2, R2.3 (1), R2.4 (1), RESET0.A (P), RESET0.A' (P1) and 16 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C8.2, C10.1, C12.2, R2.3 (1), R2.4 (1), RESET0.A (P), RESET0.A' (P1) and 16 more in the pin evidence |
| 2 | RESET | C5.2, R8.1, RESET0.B (S), RESET0.B' (S1), U2.29 (RESET) |
| 1 | VBUS | D3.A, X1.VBUS |
| 7 | VIN | C12.1, U1.1 (IN), U1.3 (EN) |
