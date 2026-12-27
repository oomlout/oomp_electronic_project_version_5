# USB Boarduino 2.0 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Control and status

Use the control or status pins · Exposes 3V, GND, RST, VCC · connects to S1 EVQQ2 / C4 0.1uF

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3V | C3.1, IC2.17 (3V3OUT) |
| 2 | GND | C1.2, C2.-, C3.2, C5.1, C6.1, D1.C, D2.C, IC1.22 (AGND), IC1.8 (GND), IC2.18 (GND2), IC2.21 (GND3), IC2.25 (AGND) and 7 more in the pin evidence |
| 4 | RST | C4.2, IC1.1 (PC6(/RESET/PCI14)), JP3.5, R1.2, S1.A (P), S1.A' (P1) |
| 1 | VCC | C2.+, IC1.20 (AVCC), IC1.7 (VCC), IC2.4 (VCCIO), JP3.2, R1.1, R2.2, SJ1.2 |

## JA1 · Analog inputs

All six analog lines from channel 0 through channel 5 reach the AVR.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANALOG0 | IC1.23 ((PCI8/ADC0)PC0) |
| 2 | ANALOG1 | IC1.24 ((PCI9/ADC1)PC1) |
| 3 | ANALOG2 | IC1.25 ((PCI10/ADC2)PC2) |
| 4 | ANALOG3 | IC1.26 ((PCI11/ADC3)PC3) |
| 5 | ANALOG4 | IC1.27 ((PCI12/ADC4/SDA)PC4) |
| 6 | ANALOG5 | IC1.28 ((PCI13/ADC5/SCL)PC5) |

## JD1 · UART serial

Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / IC2 FT232R

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DIGITAL2 | IC1.4 ((PCI18/INT0)PD2) |
| 4 | DIGITAL3 | IC1.5 ((PCI19/INT1/OC2B)PD3) |
| 5 | DIGITAL4 | IC1.6 ((PCI20/XCK/T0)PD4) |
| 6 | DIGITAL5 | IC1.11 ((PCI21/T1/OC0B)PD5) |
| 7 | DIGITAL6 | IC1.12 ((PCI22/AIN0OC0A)PD6) |
| 8 | DIGITAL7 | IC1.13 ((PCI23/AIN1)PD7) |
| 1 | RXD | IC1.2 ((PCI16/RXD)PD0), R4.1 |
| 2 | TXD | IC1.3 ((PCI17/TXD)PD1), IC2.5 (RXD) |

## JD2 · SPI access

Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / JP3 PINHD-2X3

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | IC1.21 (AREF) |
| 1 | DIGITAL8 | IC1.14 ((PCI0/ICP/CLKO)PB0) |
| 2 | DIGITAL9 | IC1.15 ((PCI1/OC1A/OC1S)PB1) |
| 3 | DIGITAL10 | IC1.16 ((PCI2/SS/OC1B)PB2) |
| 7 | GND | C1.2, C2.-, C3.2, C5.1, C6.1, D1.C, D2.C, IC1.22 (AGND), IC1.8 (GND), IC2.18 (GND2), IC2.21 (GND3), IC2.25 (AGND) and 7 more in the pin evidence |
| 5 | MISO | IC1.18 ((PCI4/MISO)PB4), JP3.1 |
| 4 | MOSI | IC1.17 ((PCI3/MOSI/OC2A)PB3), JP3.4 |
| 6 | SCK | IC1.19 ((PCI5/SCK)PB5), JP3.3, R3.1 |
