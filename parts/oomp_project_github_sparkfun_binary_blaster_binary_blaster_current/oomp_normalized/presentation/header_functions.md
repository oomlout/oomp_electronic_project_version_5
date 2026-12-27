# Binary Blaster · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial access

RX-I and TX-O reach the AVR. DTR couples through C2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.1 |
| 5 | GND | BAT1.GND@1 (-), C1.1, JP3.6, JP4.2, JP4.3, JP8.1, JP9.2, JP9.3, JP10.1, JP11.2, JP11.3, JP12.1 and 14 more in the pin evidence |
| 6 | GND | BAT1.GND@1 (-), C1.1, JP3.6, JP4.2, JP4.3, JP8.1, JP9.2, JP9.3, JP10.1, JP11.2, JP11.3, JP12.1 and 14 more in the pin evidence |
| 3 | RX-I | U$7.2 (PD0(RXD)) |
| 2 | TX-O | U$7.3 (PD1(TXD)) |
| 4 | unconnected-(JP1-Pad4) | — |

## JP3 · AVR serial programming

Programming lines C, D and E also serve segments. RESET, 3.3 V and ground complete the row.

[Highlight B24](functional_blocks.html#B24) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.2, R1.P$2 (2), S1.3 (S), U$7.20 (AVCC), U$7.21 (AREF), U$7.7 (VCC) |
| 4 | C | U$1.4 (C), U$6.4 (C), U$7.17 (PB3(MOSI/OC2)) |
| 1 | D | U$1.2 (D), U$6.2 (D), U$7.18 (PB4(MISO)) |
| 3 | E | U$1.1 (E), U$6.1 (E), U$7.19 (PB5(SCK)) |
| 6 | GND | BAT1.GND@1 (-), C1.1, JP1.5, JP1.6, JP4.2, JP4.3, JP8.1, JP9.2, JP9.3, JP10.1, JP11.2, JP11.3 and 15 more in the pin evidence |
| 5 | RESET | C2.2, R1.P$1 (1), U$7.1 (PC6(/RESET)) |
