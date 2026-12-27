# Adafruit AD5693 R Breakout Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · DAC control

SCL and SDA reach IC2. Pins 5 and 6 are A0 and LDAC.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | IC2.6 (A0), R1.8 (2), SJ1.2 |
| 2 | GND | C1.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC2.5 (GND), JP2.2 and 4 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC2.7 (SCL), R1.4 (1) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC2.8 (SDA), R1.3 (1) |
| 1 | VCC | C3.1, C4.1, CONN3.2 (V+), CONN4.2 (V+), IC2.1 (VDD), IC2.2 (VLOGIC), IC2.3 (~{RESET}), R1.5 (2), R1.6 (2), R2.2, SJ1.1 |
| 6 | ~{LDAC} | IC2.4 (~{LDAC}), R1.7 (2) |

## JP2 · Voltage output

VOUT shares X1 and IC2. Pin 2 is GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC2.5 (GND), JP1.2 and 4 more in the pin evidence |
| 1 | VOUT | IC2.10 (VOUT), X1.2 |

## JP3 · Reference

Pin 1 reaches VREF and C1. Pin 2 returns GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC2.5 (GND), JP1.2 and 4 more in the pin evidence |
| 1 | VREF | C1.1, IC2.9 (VREF) |
