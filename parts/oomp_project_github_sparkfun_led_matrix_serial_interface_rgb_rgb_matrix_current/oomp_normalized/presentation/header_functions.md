# RGB Matrix · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · SPI feed

MOSI, SCK and CS reach IC3. MISO is on JP3.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CS | IC3.14 (PB2(SS/OC1B)), JP3.4 |
| 1 | GND | C3.2, C4.1, C5.2, C6.2, C7.C (-), C8.C (-), C9.C (-), C10.2, IC1.8 (GND), IC2.8 (GND), IC3.21 (AGND), IC3.3 (GND) and 6 more in the pin evidence |
| 2 | MOSI | IC3.15 (PB3(MOSI/OC2)), U2.4 |
| 4 | SCK | IC3.17 (PB5(SCK)), JP3.3, U2.3 |
| 5 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), C10.1, IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF) and 8 more in the pin evidence |
| 6 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), C10.1, IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF) and 8 more in the pin evidence |

## JP3 · SPI return

MISO, SCK and CS reach IC3. MOSI is on JP4.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS | IC3.14 (PB2(SS/OC1B)), JP4.3 |
| 6 | GND | C3.2, C4.1, C5.2, C6.2, C7.C (-), C8.C (-), C9.C (-), C10.2, IC1.8 (GND), IC2.8 (GND), IC3.21 (AGND), IC3.3 (GND) and 6 more in the pin evidence |
| 5 | MISO | IC3.16 (PB4(MISO)), U2.1 |
| 3 | SCK | IC3.17 (PB5(SCK)), JP4.4, U2.3 |
| 1 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), C10.1, IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF) and 8 more in the pin evidence |
| 2 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), C10.1, IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF) and 8 more in the pin evidence |

## JP1 · Matrix rows 5–8

ROW5 to ROW8 reach ULN2803. Twelve RGB columns use the shift-register resistor paths.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1 | R18.2 |
| 4 | B3 | R20.2 |
| 11 | B5 | R22.2 |
| 14 | B7 | R24.2 |
| 2 | G1 | R2.2 |
| 5 | G3 | R4.2 |
| 13 | G6 | R7.2 |
| 16 | G8 | R9.2 |
| 3 | R2 | R11.2 |
| 6 | R4 | R13.2 |
| 12 | R5 | R14.2 |
| 15 | R7 | R16.2 |
| 10 | ROW5 | ULN2803.15 |
| 9 | ROW6 | ULN2803.16 |
| 8 | ROW7 | ULN2803.17 |
| 7 | ROW8 | ULN2803.18 |

## JP2 · Matrix rows 1–4

ROW1 to ROW4 reach ULN2803. Twelve RGB columns use the shift-register resistor paths.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | B2 | R19.2 |
| 12 | B4 | R21.2 |
| 5 | B6 | R23.2 |
| 2 | B8 | R25.2 |
| 14 | G2 | R3.2 |
| 11 | G4 | R5.2 |
| 6 | G5 | R6.2 |
| 3 | G7 | R8.2 |
| 16 | R1 | R10.2 |
| 13 | R3 | R12.2 |
| 4 | R6 | R15.2 |
| 1 | R8 | R17.2 |
| 10 | ROW1 | ULN2803.11 |
| 9 | ROW2 | ULN2803.12 |
| 8 | ROW3 | ULN2803.13 |
| 7 | ROW4 | ULN2803.14 |

## U2 · AVR programming

MISO, MOSI, SCK and RST reach IC3. Supply and ground complete the ISP row.

[Highlight B20](functional_blocks.html#B20) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C3.2, C4.1, C5.2, C6.2, C7.C (-), C8.C (-), C9.C (-), C10.2, IC1.8 (GND), IC2.8 (GND), IC3.21 (AGND), IC3.3 (GND) and 6 more in the pin evidence |
| 1 | MISO | IC3.16 (PB4(MISO)), JP3.5 |
| 4 | MOSI | IC3.15 (PB3(MOSI/OC2)), JP4.2 |
| 5 | RST | IC3.29 (PC6(/RESET)), R1.1 |
| 3 | SCK | IC3.17 (PB5(SCK)), JP3.3, JP4.4 |
| 2 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), C10.1, IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF) and 9 more in the pin evidence |
