# Adafruit 555 PWM Output STEMMA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · PWM output

Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, D2.C, IC1.1 (GND), JP2.3, U1.3 (GND), U2.2 (GND), X4.1 |
| 1 | SIGNAL | JP2.1, SJ2.2, U1.4 (Y), X4.3 |
| 2 | VIN | C5.1, JP2.2, U2.1 (IN), U2.3 (EN), X4.2 |

## JP2 · PWM output

Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, D2.C, IC1.1 (GND), JP1.3, U1.3 (GND), U2.2 (GND), X4.1 |
| 1 | SIGNAL | JP1.1, SJ2.2, U1.4 (Y), X4.3 |
| 2 | VIN | C5.1, JP1.2, U2.1 (IN), U2.3 (EN), X4.2 |
