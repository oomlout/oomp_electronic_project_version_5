# Adafruit LSM303 DLHC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Motion bus

SCL and SDA cross Q2 and Q1. INT2, INT1 and DRDY come directly from U1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DRDY | U1.9 (DRDY) |
| 6 | GND | C1.2 (P$2), C2.2 (P$2), C3.1 (P$1), C5.2 (P$2), U1.10 (GND), U1.11 (GND), U1.7 (GND), U2.2 (GND) |
| 4 | INT1 | U1.5 (INT1) |
| 3 | INT2 | U1.4 (INT2) |
| 1 | SCL_5V | Q2.3 (D), R4.1 |
| 2 | SDA_5V | Q1.3 (D), R3.1 |
| 8 | VDD | C1.1 (P$1), C2.1 (P$1), Q1.1 (G), Q2.1 (G), R1.2, R2.2, U1.1 (VDDIO), U1.14 (VDD), U2.5 (OUT) |
| 7 | VIN | C5.1 (P$1), R3.2, R4.2, U2.1 (IN), U2.3 (EN) |
