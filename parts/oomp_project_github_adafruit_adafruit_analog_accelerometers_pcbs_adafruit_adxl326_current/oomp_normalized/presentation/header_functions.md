# Adafruit ADXL326 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Analog signals

Measure or supply an analog signal · Exposes +3V3, +5V, GND, ST, XOUT, YOUT, ZOUT · connects to IC1 ADXL33X / C4 0.1uF

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, IC1.14 (VS1), IC1.15 (VS), IC2.5 (VOUT) |
| 1 | +5V | C5.1, IC2.1 (VIN), IC2.3 (EN) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC1.3 (GND), IC1.5 (GND1), IC1.6 (GND2), IC1.7 (GND3), IC2.2 (GND) |
| 7 | ST | IC1.2 (ST) |
| 6 | XOUT | C4.1, IC1.12 (XOUT) |
| 5 | YOUT | C3.1, IC1.10 (YOUT) |
| 4 | ZOUT | C2.1, IC1.8 (ZOUT) |
