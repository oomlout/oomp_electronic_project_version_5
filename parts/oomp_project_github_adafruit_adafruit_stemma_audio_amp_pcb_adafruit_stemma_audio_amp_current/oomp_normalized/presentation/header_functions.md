# Adafruit STEMMA Audio Amp · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Amplifier input

SIGNAL reaches R4 and couples via C2 and R1 to IN+. VIN and GND are shared with X4.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, D2.C, JP2.1, R4.1 (E), U2.7 (GND), X4.1 |
| 1 | SIGNAL | JP2.3, R4.3 (A), X4.3 |
| 2 | VIN | C1.1, C4.1, C7.1, JP2.2, SJ1.2, U2.1 (/SD), U2.6 (VDD), X4.2 |

## JP2 · Audio in and speaker out

SIGNAL feeds R4. Pins 4 and 5 carry VO+ and VO- after FB1 and FB2, also on X2 in reverse order.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, D2.C, JP1.3, R4.1 (E), U2.7 (GND), X4.1 |
| 3 | SIGNAL | JP1.1, R4.3 (A), X4.3 |
| 2 | VIN | C1.1, C4.1, C7.1, JP1.2, SJ1.2, U2.1 (/SD), U2.6 (VDD), X4.2 |
| 4 | VO+ | C6.1, FB1.2 (P$2), X2.2 |
| 5 | VO- | C5.1, FB2.2 (P$2), X2.1 |
