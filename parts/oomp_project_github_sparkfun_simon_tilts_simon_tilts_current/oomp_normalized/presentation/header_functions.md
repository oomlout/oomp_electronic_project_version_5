# Simon Tilts · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Digital I/O

A3–5, D9, PB6, PB7 and MOSI reach the AVR. MOSI alone is a partial bus.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, JP3.2, R1.P$2 (2), R2.P$2 (2), R3.P$2 (2), R4.P$2 (2), R5.P$2 (2), S1.3 (S), U$7.20 (AVCC), U$7.21 (AREF), U$7.7 (VCC) |
| 5 | A3 | U$7.26 (PC3(ADC3)) |
| 6 | A4 | U$7.27 (PC4(ADC4/SDA)) |
| 7 | A5 | U$7.28 (PC5(ADC5/SCL)) |
| 3 | D9 | U$7.15 (PB1(OC1A)) |
| 2 | GND | BAT1.GND@1 (-), C1.1, JP1.5, JP1.6, JP3.6, U$4.D-, U$4.E-, U$5.D-, U$5.E-, U$6.D-, U$6.E-, U$7.22 (GND) and 1 more in the pin evidence |
| 4 | MOSI | JP3.4, U$7.17 (PB3(MOSI/OC2)) |
| 9 | PB6 | U$7.9 (PB6(XTAL1/TOSC1)) |
| 8 | PB7 | U$7.10 (PB7(XTAL2/TOSC2)) |

## JP1 · Serial access

RX-I and TX-O reach the AVR. DTR couples through C2.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.1 |
| 5 | GND | BAT1.GND@1 (-), C1.1, JP3.6, JP4.2, U$4.D-, U$4.E-, U$5.D-, U$5.E-, U$6.D-, U$6.E-, U$7.22 (GND), U$7.8 (GND) |
| 6 | GND | BAT1.GND@1 (-), C1.1, JP3.6, JP4.2, U$4.D-, U$4.E-, U$5.D-, U$5.E-, U$6.D-, U$6.E-, U$7.22 (GND), U$7.8 (GND) |
| 3 | RX-I | U$7.2 (PD0(RXD)) |
| 2 | TX-O | U$7.3 (PD1(TXD)) |
| 4 | unconnected-(JP1-Pad4) | — |

## JP3 · Serial programming

MISO, MOSI and SCK share the programming rows with reset, supply and ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.2, JP4.1, R1.P$2 (2), R2.P$2 (2), R3.P$2 (2), R4.P$2 (2), R5.P$2 (2), S1.3 (S), U$7.20 (AVCC), U$7.21 (AREF), U$7.7 (VCC) |
| 6 | GND | BAT1.GND@1 (-), C1.1, JP1.5, JP1.6, JP4.2, U$4.D-, U$4.E-, U$5.D-, U$5.E-, U$6.D-, U$6.E-, U$7.22 (GND) and 1 more in the pin evidence |
| 1 | MISO | SG1.+ (1), U$7.18 (PB4(MISO)) |
| 4 | MOSI | JP4.4, U$7.17 (PB3(MOSI/OC2)) |
| 5 | RESET | C2.2, R1.P$1 (1), U$7.1 (PC6(/RESET)) |
| 3 | SCK | S2.1 (O), U$7.19 (PB5(SCK)) |
