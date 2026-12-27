# Adafruit Infineon Trust M · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Trust M project versus OPTIGA_TRUST_X device. Verify fitted variant against the source BOM and exact device pinout.

## JP1 · Security bus

SCL and SDA reach IC1 and QT. Pin 5 reaches IC1 RST.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), IC1.1 (GND), IC1.2 (GND), IC1.4 (GND), IC1.5 (GND), IC1.6 (GND), IC1.7 (GND), IC1.THERM (GND), R3.2 |
| 5 | RESET | IC1.9 (RST), R1.1 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.8 (SCL), R5.1 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.3 (SDA), R4.1 |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), D1.A, IC1.10 (VCC), R1.2, R4.2, R5.2 |
