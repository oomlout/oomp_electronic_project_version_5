# Adafruit MCP23017 GPIO Expander · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · I²C and control

SCL/SDA and RESET reach IC1.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP7.1 and 19 more in the pin evidence |
| 5 | RESET | IC1.14 (~{RESET}), R3.3 (1) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.8 (SCL), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.9 (SDA), R3.7 (2) |
| 1 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.5 (VDD), R1.1, R1.2 (1), R2.2 and 3 more in the pin evidence |

## JP1 · Control contacts

A0–2 select the address. INTA and INTB are separate interrupt lines.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A0 | ADDR0.1, IC1.11 (A0), R1.6 (2) |
| 4 | A1 | ADDR1.1, IC1.12 (A1), R1.5 (2) |
| 5 | A2 | ADDR2.1, IC1.13 (A2), R3.4 (1) |
| 1 | INTA | IC1.16 (INTA), R1.8 (2) |
| 2 | INTB | IC1.15 (INTB), R1.7 (2) |

## JP2 · Digital I/O

GPA0 through GPA7 reach IC1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPA0 | IC1.17 (GPA0) |
| 2 | GPA1 | IC1.18 (GPA1) |
| 3 | GPA2 | IC1.19 (GPA2) |
| 4 | GPA3 | IC1.20 (GPA3) |
| 5 | GPA4 | IC1.21 (GPA4) |
| 6 | GPA5 | IC1.22 (GPA5) |
| 7 | GPA6 | IC1.23 (GPA6) |
| 8 | GPA7 | IC1.24 (GPA7) |

## JP6 · Digital I/O

GPB0 through GPB7 reach IC1. Pin 1 follows original copper and schematic.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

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

## JP7 · Ground access

Shared contacts on GND.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |

## JP8 · Ground access

Shared contacts on GND.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.6 (VSS), IC1.EXP (VSS), JP5.2 and 12 more in the pin evidence |
