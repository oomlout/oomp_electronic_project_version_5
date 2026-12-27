# Adafruit PAM8302 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Audio input and shutdown

AIN+ and AIN- span VR1. C1/R1 and C2/R2 feed U1. SD has a 10k pull to VCC.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AIN+ | VR1.3 (E) |
| 4 | AIN- | C2.2, VR1.1 (A) |
| 1 | GND | C3.2, C4.2, C5.2, U1.7 (GND) |
| 3 | SD | R3.2, U1.1 (/SD) |
| 2 | VCC | C3.1, R3.1, U1.6 (VDD) |
