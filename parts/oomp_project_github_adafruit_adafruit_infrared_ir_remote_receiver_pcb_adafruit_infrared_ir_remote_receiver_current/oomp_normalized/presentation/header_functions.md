# Adafruit Infrared IR Remote Receiver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · IR output

Pin 1 takes the selected SW1 output. VIN and GND also reach X4.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP3.5, O1.1 (GND), O1.2 (GND), O2.3 (GND), O2.MT (GND), X4.1 |
| 1 | SIGNAL | JP3.3, SJ2.2, SW1.B (P), X4.3 |
| 2 | VIN | JP3.4, R1.2, R4.1, SJ1.2, X4.2 |

## JP3 · IR selection

OUTH comes from O2 and OUTV from O1. SIGNAL is the SW1 common. Check switch position.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, D2.C, JP1.3, O1.1 (GND), O1.2 (GND), O2.3 (GND), O2.MT (GND), X4.1 |
| 1 | OUTH | O2.1 (OUT), SW1.A (O) |
| 2 | OUTV | O1.3 (OUT), SW1.C (S) |
| 3 | SIGNAL | JP1.1, SJ2.2, SW1.B (P), X4.3 |
| 4 | VIN | JP1.2, R1.2, R4.1, SJ1.2, X4.2 |
