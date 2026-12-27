# Spark Fun HX711 Load Cell · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Bridge channel B

B+ and B- reach INB+ and INB- directly without the A channel RC filter.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B+ | U1.10 (INB+) |
| 2 | B- | U1.9 (INB-) |

## J1 · HX711 data and clock

DAT and SCK connect to DOUT and PD_SCK. VDD and VCC feed separate digital and analog supply pins.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DAT | U1.12 (DOUT) |
| 5 | GND | C2.1, C3.2, C4.2, C5.2, C6.2, C7.2, JP4.1, JP4.4, R2.1, SJ2.1, U1.14 (XI), U1.5 (AGND) |
| 4 | SCK | U1.11 (PD_SCK) |
| 2 | VCC | C5.1, C6.1, Q1.2 (E), R5.2, U1.1 (VSUP) |
| 1 | VDD | C4.1, U1.16 (DVDD) |

## JP4 · Bridge A and excitation

A+ and A- reach INA± via R4/R3. Pin 5 supplies AVDD after L1. Pins 1 and 4 are ground.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A+ | R4.1 |
| 3 | A- | R3.1 |
| 5 | AVDD | C3.1, C7.1, L1.1 |
| 1 | GND | C2.1, C3.2, C4.2, C5.2, C6.2, C7.2, J1.5, R2.1, SJ2.1, U1.14 (XI), U1.5 (AGND) |
| 4 | GND | C2.1, C3.2, C4.2, C5.2, C6.2, C7.2, J1.5, R2.1, SJ2.1, U1.14 (XI), U1.5 (AGND) |
