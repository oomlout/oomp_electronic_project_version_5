# Metro Mini 328 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## AD0 · I²C access

Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U2 ATMEGA328P / CONN1 STEMMA_I2C_QT

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AD0 | U2.19 ((ADC0)PC0) |
| 2 | AD1 | U2.20 ((ADC1)PC1) |
| 3 | AD2 | U2.21 ((ADC2)PC2) |
| 4 | AD3 | U2.22 ((ADC3)PC3) |
| 5 | AD4/SDA | CONN1.3 (SDA), U2.23 ((ADC4)PC4) |
| 6 | AD5/SCL | CONN1.4 (SCL), U2.24 ((ADC5)PC5) |

## AD1 · SPI access

Access the synchronous serial bus · Exposes IO8, IO9, MISO, MOSI, SCK, SS · connects to U2 ATMEGA328P

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IO8 | U2.10 ((ICP)PB0) |
| 2 | IO9 | U2.11 ((OC1)PB1) |
| 5 | MISO | U2.14 ((MISO)PB4) |
| 4 | MOSI | U2.13 ((MOSI)PB3) |
| 6 | SCK | L0.A, U2.15 ((SCK)PB5) |
| 3 | SS | U2.12 ((SS)PB2) |

## IOL0 · Digital I/O and serial

IO0 reaches RXD through R11. TXD and IO2 to IO7 are also exposed.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | IO0 | R11.1, U2.26 ((RXD)PD0) |
| 6 | IO2 | U2.28 ((INT0)PD2) |
| 5 | IO3 | U2.1 ((INT1)PD3) |
| 4 | IO4 | U2.2 ((TO)PD4) |
| 3 | IO5 | U2.7 ((T1)PD5) |
| 2 | IO6 | U2.8 ((AIN0)PD6) |
| 1 | IO7 | U2.9 ((AIN1)PD7) |
| 7 | TXD | U2.27 ((TXD)PD1), U3.20 (RXD) |

## POWER1 · Control and status

Use the control or status pins · Exposes +5V, 3.3V, AREF, GND, RESET, VBUS, VIN · connects to U2 ATMEGA328P / RESET0 KMR2

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C2.2, D1.C, D4.A, D5.A, ON0.A, U1.5 (OUT), U4.1 (IN), U4.3 (EN), VSELECT0.3 |
| 3 | 3.3V | C3.2, C8.1, U3.5 (VIO), U3.6 (VDD), U3.7 (REGIN), U4.5 (OUT), VSELECT0.1 |
| 8 | AREF | C4.2, U2.17 (AREF) |
| 5 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C8.2, C10.1, C12.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), R1.1 and 16 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.1, C4.1, C6.1, C8.2, C10.1, C12.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), R1.1 and 16 more in the pin evidence |
| 2 | RESET | C5.2, R8.1, RESET0.B (S), RESET0.B' (S1), U2.25 (RESET) |
| 1 | VBUS | D1.A, R6.2, X3.A4B9 (VBUS), X3.B4A9 (VBUS) |
| 7 | VIN | C12.1, U1.1 (IN), U1.3 (EN) |
