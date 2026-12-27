# Pixie · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## IN0 · Pixel in

DIN feeds IC1 RA5. Pins 1 and 3 carry 5V and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/pixel`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | 5V | C2.2, LED1.ANODE (VCC), OUT0.P$1 (1), R7.2 |
| P$2 | DIN | IC1.2 (RA5/PWM1) |
| P$3 | GND | C2.1, OUT0.P$3 (3), Q2.2 (E), Q4.2 (E), Q6.2 (E), R1.1, R3.1, R5.1, R9.1 |

## OUT0 · Pixel out

DOUT from RA4 reaches pin 2 via R8. Pins 1 and 3 carry 5V and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/pixel`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | 5V | C2.2, IN0.P$1 (1), LED1.ANODE (VCC), R7.2 |
| P$3 | GND | C2.1, IN0.P$3 (3), Q2.2 (E), Q4.2 (E), Q6.2 (E), R1.1, R3.1, R5.1, R9.1 |
| P$2 | Net-(OUT0-2) | R8.1 |
