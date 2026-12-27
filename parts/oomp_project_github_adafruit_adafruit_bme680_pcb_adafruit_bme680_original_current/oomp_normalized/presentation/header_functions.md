# Adafruit BME680 Original · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Device identity disagreement BME680 / BME280

## JP2 · I²C access + SPI access

Exposes 3.3V, CS, GND, SCK/SCL, SDI/SDA, SDO/ADR, VIN · connects to Q1 2N7002D / U1 BME280

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, Q1.2 (G), Q1.5 (G), R1.2, R3.2 (1), R3.4 (1), R4.2, U1.6 (VDDIO), U1.8 (VDD), U2.5 (OUT) |
| 7 | CS | D2.C |
| 3 | GND | C1.2, C3.2, U1.1 (GND), U1.7 (GND), U2.2 (GND) |
| 4 | SCK/SCL | Q1.6 (D), R3.8 (2) |
| 6 | SDI/SDA | Q1.3 (D), R3.6 (2) |
| 5 | SDO/ADR | R4.1, U1.5 (SDO) |
| 1 | VIN | C1.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
