# Adafruit LED Arcade Button 1x4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + UPDI programming

Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC2 ATTINY8X7-MU / JP5 HEADER-1X670MIL

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, C3.2, C4.2, C8.2, C9.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C and 32 more in the pin evidence |
| 5 | INT | IC2.14 (PB2/TX/TA.2), JP5.5 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC2.16 (PB0/SCL/TA.0/Y5/AIN11), JP5.3, R3.2 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC2.15 (PB1/SDA/TA.1/Y4/AIN0), JP5.4, R8.2 |
| 6 | UPDI | IC2.23 (PA0/UPDI/~{RESET}), JP5.6, R7.1 |
| 1 | VCC | C2.1, C3.1, C4.1, C9.1, CONN3.2 (V+), CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), IC2.4 (VDD), JP5.1, R3.1, R7.2 and 2 more in the pin evidence |

## JP5 · I²C access + UPDI programming

Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC2 ATTINY8X7-MU / JP1 HEADER-1X670MIL

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, C3.2, C4.2, C8.2, C9.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C and 32 more in the pin evidence |
| 5 | INT | IC2.14 (PB2/TX/TA.2), JP1.5 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC2.16 (PB0/SCL/TA.0/Y5/AIN11), JP1.3, R3.2 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC2.15 (PB1/SDA/TA.1/Y4/AIN0), JP1.4, R8.2 |
| 6 | UPDI | IC2.23 (PA0/UPDI/~{RESET}), JP1.6, R7.1 |
| 1 | VCC | C2.1, C3.1, C4.1, C9.1, CONN3.2 (V+), CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), IC2.4 (VDD), JP1.1, R3.1, R7.2 and 2 more in the pin evidence |
