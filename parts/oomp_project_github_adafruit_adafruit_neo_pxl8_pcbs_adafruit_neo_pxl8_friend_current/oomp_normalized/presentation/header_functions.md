# Adafruit Neo PXL8 Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pixel inputs

Pins 8 down to 1 feed U1 channels 0 through 7. Pins 9 and 10 supply GND and 3.3V.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C2.1, IC3.3 (~{SHDN}), IC3.5 (VIN) |
| 9 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), NEO_OUT2.1 and 9 more in the pin evidence |
| 8 | NEO_IN0 | U1.2 (A1) |
| 7 | NEO_IN1 | U1.3 (A2) |
| 6 | NEO_IN2 | U1.4 (A3) |
| 5 | NEO_IN3 | U1.5 (A4) |
| 4 | NEO_IN4 | U1.6 (A5) |
| 3 | NEO_IN5 | U1.7 (A6) |
| 2 | NEO_IN6 | U1.8 (A7) |
| 1 | NEO_IN7 | U1.9 (A8) |

## NEO_OUT2 · Pixel outputs

Even pins 16 down to 2 share buffered channels 0 through 7 with CN2 and CN1. Odd pins return ground.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 11 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 13 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 15 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 3 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 5 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 7 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 9 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC3.2 (GND), JP1.9 and 2 more in the pin evidence |
| 16 | NEO_OUT0 | CN2.8, R1.8 (2) |
| 14 | NEO_OUT1 | CN2.6, R1.7 (2) |
| 12 | NEO_OUT2 | CN2.4, R1.6 (2) |
| 10 | NEO_OUT3 | CN2.2, R1.5 (2) |
| 8 | NEO_OUT4 | CN1.8, R2.8 (2) |
| 6 | NEO_OUT5 | CN1.6, R2.7 (2) |
| 4 | NEO_OUT6 | CN1.4, R2.6 (2) |
| 2 | NEO_OUT7 | CN1.2, R2.5 (2) |
