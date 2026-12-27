# Adafruit VL6180 X · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 2.8V, GND, GPIO_OUT, SCL, SDA, SHDN, VIN · connects to U1 VL6180X / Q1 BSS138

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 2.8V | C1.2, C2.1, Q1.1 (G), Q2.1 (G), R1.2, R2.2, R5.2, R6.2, U1.10 (AVDD), U1.8 (AVDD_VCS), U2.5 (OUT) |
| 5 | GND | C1.1, C2.2, C3.2, U1.12 (AVSS), U1.9 (AVSS_VCS), U2.2 (GND) |
| 4 | GPIO_OUT | R2.1, U1.1 (GPIO1) |
| 2 | SCL | Q1.3 (D), R3.1 |
| 1 | SDA | Q2.3 (D), R4.1 |
| 3 | SHDN | D1.C |
| 7 | VIN | C3.1, R3.2, R4.2, U2.1 (IN), U2.3 (EN) |
