# Adafruit PCF8575 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP8.1 and 13 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC2.19 (SCL), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC2.20 (SDA), R3.7 (2) |
| 1 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP7.1, JP7.2, JP7.3 and 9 more in the pin evidence |

## JP3 · Expander address and interrupt

A0 through A2 select the bus address and INTA reaches IC2 INT.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A0 | ADDR0.1, IC2.18 (A0), R1.7 (2) |
| 3 | A1 | ADDR1.1, IC2.23 (A1), R1.6 (2) |
| 4 | A2 | ADDR2.1, IC2.24 (A2), R1.5 (2) |
| 1 | INTA | IC2.22 (INT), R3.3 (1) |

## JP2 · Expander port A

GPA0 through GPA7 reach IC2 pins P00 through P07 for external I/O.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPA0 | IC2.1 (P00) |
| 2 | GPA1 | IC2.2 (P01) |
| 3 | GPA2 | IC2.3 (P02) |
| 4 | GPA3 | IC2.4 (P03) |
| 5 | GPA4 | IC2.5 (P04) |
| 6 | GPA5 | IC2.6 (P05) |
| 7 | GPA6 | IC2.7 (P06) |
| 8 | GPA7 | IC2.8 (P07) |

## JP6 · Expander port B

GPB0 through GPB7 reach IC2 pins P08 through P15 for external I/O.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPB0 | IC2.10 (P08) |
| 2 | GPB1 | IC2.11 (P09) |
| 3 | GPB2 | IC2.12 (P10) |
| 4 | GPB3 | IC2.13 (P11) |
| 5 | GPB4 | IC2.14 (P12) |
| 6 | GPB5 | IC2.15 (P13) |
| 7 | GPB6 | IC2.16 (P14) |
| 8 | GPB7 | IC2.17 (P15) |

## JP7 · Power rails

Exposes VCC

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 2 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 3 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 4 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 5 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 6 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 7 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |
| 8 | VCC | ADDR0.2, ADDR1.2, ADDR2.2, C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC2.21 (VDD), JP4.1, R3.1, R3.2 (1) and 2 more in the pin evidence |

## JP8 · Ground access

Connect the common return · Exposes GND

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC2.9 (VSS), IC2.THERM (VSS), JP4.2 and 6 more in the pin evidence |
