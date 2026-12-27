# Menta · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Review the 107 copper-only groups in the prototype area before whole-board reuse.

## JP1 · Analog inputs

All six analog lines from channel 0 through channel 5 reach the AVR.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANALOG0 | IC1.23 ((PCI8/ADC0)PC0), U$2.A0 |
| 2 | ANALOG1 | IC1.24 ((PCI9/ADC1)PC1), U$2.A1 |
| 3 | ANALOG2 | IC1.25 ((PCI10/ADC2)PC2), U$2.A2 |
| 4 | ANALOG3 | IC1.26 ((PCI11/ADC3)PC3), U$2.A3 |
| 5 | ANALOG4 | IC1.27 ((PCI12/ADC4/SDA)PC4), U$2.A4 |
| 6 | ANALOG5 | IC1.28 ((PCI13/ADC5/SCL)PC5), U$2.A5 |

## JP2 · Power and reset

The shield row repeats RST alongside +3V3, +5V, +9V and two returns.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C7.+, IC2.3 (OUT), U$2.3V |
| 3 | +5V | IC1.20 (AVCC), IC1.7 (VCC), IC2.2 (IN), JP3.2, PWR_SEL0.2, R1.1, R2.1, U$2.5V |
| 6 | +9V | C1.1, C3.+, D1.C, IC3.1 (VI), U$2.VIN |
| 4 | GND | C1.2, C2.2, C3.-, C4.-, C5.2, C7.-, D2.K (C), D3.K (C), IC1.22 (AGND), IC1.8 (GND), IC2.1 (GND), IC3.2 (GND) and 11 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.-, C4.-, C5.2, C7.-, D2.K (C), D3.K (C), IC1.22 (AGND), IC1.8 (GND), IC2.1 (GND), IC3.2 (GND) and 11 more in the pin evidence |
| 1 | RST | C6.2, IC1.1 (PC6(/RESET/PCI14)), JP3.5, R1.2, S1.3 (P), S1.4 (P1), U$2.RESET (/RESET) |

## JP4 · SPI access

Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AREF | IC1.21 (AREF), U$2.AREF |
| 8 | DIGITAL8 | IC1.14 ((PCI0/ICP/CLKO)PB0), U$2.D8 |
| 7 | DIGITAL9 | IC1.15 ((PCI1/OC1A/OC1S)PB1), U$2.D9 |
| 6 | DIGITAL10 | IC1.16 ((PCI2/SS/OC1B)PB2), U$2.D10 |
| 2 | GND | C1.2, C2.2, C3.-, C4.-, C5.2, C7.-, D2.K (C), D3.K (C), IC1.22 (AGND), IC1.8 (GND), IC2.1 (GND), IC3.2 (GND) and 12 more in the pin evidence |
| 4 | MISO | IC1.18 ((PCI4/MISO)PB4), JP3.1, U$2.D12 |
| 5 | MOSI | IC1.17 ((PCI3/MOSI/OC2A)PB3), JP3.4, U$2.D11 |
| 3 | SCK | IC1.19 ((PCI5/SCK)PB5), JP3.3, R3.1, U$2.D13 |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | DIGITAL2 | IC1.4 ((PCI18/INT0)PD2), U$2.D2 |
| 5 | DIGITAL3 | IC1.5 ((PCI19/INT1/OC2B)PD3), U$2.D3 |
| 4 | DIGITAL4 | IC1.6 ((PCI20/XCK/T0)PD4), U$2.D4 |
| 3 | DIGITAL5 | IC1.11 ((PCI21/T1/OC0B)PD5), U$2.D5 |
| 2 | DIGITAL6 | IC1.12 ((PCI22/AIN0OC0A)PD6), U$2.D6 |
| 1 | DIGITAL7 | IC1.13 ((PCI23/AIN1)PD7), U$2.D7 |
| 8 | RXD | IC1.2 ((PCI16/RXD)PD0), JP7.4, U$2.D0 |
| 7 | TXD | IC1.3 ((PCI17/TXD)PD1), JP7.5, U$2.D1 |

## JP7 · UART serial

Connect serial transmit and receive lines · Exposes GND, RTS#, RXD, TXD, USB_5V · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.-, C4.-, C5.2, C7.-, D2.K (C), D3.K (C), IC1.22 (AGND), IC1.8 (GND), IC2.1 (GND), IC3.2 (GND) and 11 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.-, C4.-, C5.2, C7.-, D2.K (C), D3.K (C), IC1.22 (AGND), IC1.8 (GND), IC2.1 (GND), IC3.2 (GND) and 11 more in the pin evidence |
| 6 | RTS# | C6.1 |
| 4 | RXD | IC1.2 ((PCI16/RXD)PD0), JP5.8, U$2.D0 |
| 5 | TXD | IC1.3 ((PCI17/TXD)PD1), JP5.7, U$2.D1 |
| 3 | USB_5V | PWR_SEL0.3 |

## PWR_SEL0 · 5V source selection

The selector exposes +5V, USB_5V and the 7805 output. Selection is unknown.

[Highlight B21](functional_blocks.html#B21) · Physical role `power_supply/rail_selector`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | IC1.20 (AVCC), IC1.7 (VCC), IC2.2 (IN), JP2.3, JP3.2, R1.1, R2.1, U$2.5V |
| 1 | N$5 | C4.+, C5.1, IC3.3 (VO) |
| 3 | USB_5V | JP7.3 |
