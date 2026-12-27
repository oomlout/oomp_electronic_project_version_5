# H2 Oh No · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes D2, GND · connects to JP4 ISP / U2 TINY85-20-DIP

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/sensor`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D2 | JP4.5, U2.7 (PB2(SCK/ADC1)) |
| 2 | GND | BAT1.2 (-), C6.2, JP4.6, LED1.K (C), U2.4 (GND) |

## JP4 · Digital I/O

Connect external digital inputs or outputs · Exposes D0, D1, D2, GND, RESET, VCC · connects to U2 TINY85-20-DIP / SG1 Buzzer

[Highlight B7](functional_blocks.html#B7) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D0 | SG1.+ (1), U2.5 (PB0(MOSI)) |
| 3 | D1 | SG1.- (2), U2.6 (PB1(MISO)) |
| 5 | D2 | JP3.1, U2.7 (PB2(SCK/ADC1)) |
| 6 | GND | BAT1.2 (-), C6.2, JP3.2, LED1.K (C), U2.4 (GND) |
| 1 | RESET | U2.1 (PB5(NRES)) |
| 4 | VCC | C6.1, S1.1 (O), U2.8 (VCC) |
