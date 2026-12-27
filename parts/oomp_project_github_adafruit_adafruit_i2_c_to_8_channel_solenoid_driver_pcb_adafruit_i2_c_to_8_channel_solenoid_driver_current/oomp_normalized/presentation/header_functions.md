# Adafruit I2 C to 8 Channel Solenoid Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify D2 to D9 diode type and variant. The Schottky library device disagrees with 1N4148 values.

## JP3 · I2C and power

GND to IC1. SCL to IC1. SDA to IC1. VCC to ADDR0.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 29 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.8 (SCL), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.9 (SDA), R3.7 (2) |
| 1 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.5 (VDD), R1.2 (1), R1.5 (2), R1.6 (2) and 2 more in the pin evidence |

## JP4 · Address and IRQ

A0 to ADDR0. A1 to ADDR1. A2 to ADDR2. INTB to IC1.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | A0 | ADDR0.1, IC1.11 (A0), R3.3 (1) |
| 3 | A1 | ADDR1.1, IC1.12 (A1), R3.4 (1) |
| 2 | A2 | ADDR2.1, IC1.13 (A2), R1.8 (2) |
| 1 | INTB | IC1.15 (INTB), R1.7 (2) |

## JP6 · Port B

GPB0 to GPB7 reach IC1. JP7 gives the ground returns.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPB0 | IC1.25 (GPB0) |
| 2 | GPB1 | IC1.26 (GPB1) |
| 3 | GPB2 | IC1.27 (GPB2) |
| 4 | GPB3 | IC1.28 (GPB3) |
| 5 | GPB4 | IC1.1 (GPB4) |
| 6 | GPB5 | IC1.2 (GPB5) |
| 7 | GPB6 | IC1.3 (GPB6) |
| 8 | GPB7 | IC1.4 (GPB7) |

## JP7 · Port returns

All eight pins share GND beside JP6.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.-, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS) and 22 more in the pin evidence |
