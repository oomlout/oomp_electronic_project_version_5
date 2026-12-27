# Adafruit HMC5883 L Compass · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, DRDY, GND, SCL_5.0V, SDA_5.0V, VIN · connects to U1 HMC5883L-T / Q2 BSS138

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.1, Q1.1 (G), Q2.1 (G), R1.2, R2.2, U1.13 (VDDIO), U1.2 (VDD), U1.4 (S1), U2.5 (OUT) |
| 6 | DRDY | U1.15 (DRDY) |
| 2 | GND | C2.2, C3.2, C5.2, U1.11 (GND2), U1.9 (GND1), U2.2 (GND) |
| 5 | SCL_5.0V | Q2.3 (D), R4.1 |
| 4 | SDA_5.0V | Q1.3 (D), R3.1 |
| 1 | VIN | C5.1, R3.2, R4.2, U2.1 (IN), U2.3 (EN) |
