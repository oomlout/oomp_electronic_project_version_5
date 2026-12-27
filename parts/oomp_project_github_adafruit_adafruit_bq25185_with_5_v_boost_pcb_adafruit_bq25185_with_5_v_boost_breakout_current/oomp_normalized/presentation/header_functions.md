# Adafruit bq25185 with 5 V Boost Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Charger access

VIN and USB VBUS feed D1/D2. Access D± on X2, VBAT, ground and IC1 enable and +5V output.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | +5V | C1.1, C2.1, C3.1, IC1.6 (VOUT), R3.1, R10.2, X1.2 |
| 4 | D+ | X2.A6 (D+), X2.B6 (D+) |
| 3 | D- | X2.A7 (D-), X2.B7 (D-) |
| 8 | EN | IC1.2 (EN), R2.2 |
| 5 | GND | C1.2, C2.2, C3.2, C6.2, C7.2, C8.2, IC1.4 (GND), IC2.4 (/CE), IC2.5 (GND), IC2.PAD (GND), LED3.C, R4.2 and 12 more in the pin evidence |
| 6 | VBAT | C8.1, IC2.2 (VBAT), VBAT0.2 |
| 2 | VBUS | D2.A, X2.A4B9 (VBUS), X2.B4A9 (VBUS) |
| 1 | VIN | D1.A |
