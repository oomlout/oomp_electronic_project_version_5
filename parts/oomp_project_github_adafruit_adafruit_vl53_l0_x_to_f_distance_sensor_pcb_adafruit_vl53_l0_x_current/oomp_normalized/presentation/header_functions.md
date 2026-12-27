# Adafruit VL53 L0 X · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 2.8V, GND, GPIO, SCL, SDA, VIN, XSHUT · connects to U1 VL53L0X / Q2 BSS138

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2.8V | C2.1, C3.1, Q1.1 (G), Q2.1 (G), R1.2, R2.2, R5.2, R6.2, U1.1 (AVDDVCSEL), U1.11 (AVDD), U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, U1.12 (GND), U1.2 (AVSSVCSEL), U1.3 (GND), U1.4 (GND), U1.6 (GND), U2.2 (GND) |
| 4 | GPIO | R6.1, U1.7 (GPIO1) |
| 6 | SCL | Q2.3 (D), R4.1 |
| 7 | SDA | Q1.3 (D), R3.1 |
| 1 | VIN | C1.1, R3.2, R4.2, U2.1 (IN), U2.3 (EN) |
| 5 | XSHUT | D1.C |
