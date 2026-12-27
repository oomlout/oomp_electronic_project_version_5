# Spark Fun VL6180 Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U3 marked MIC5219 3.3V on a 2.8V named rail. Verify assembly.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, GPIO0, GPIO1, SCL, SDA, VCC · connects to Q1 BSS138 / R5 2.2k

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C4.2, U1.12 (GND), U1.9 (AVSS_VCSEL), U3.2 (GND) |
| 5 | GPIO0 | R7.2 |
| 6 | GPIO1 | R8.2 |
| 4 | SCL | Q1.3 (D), R5.1 |
| 3 | SDA | Q2.3 (D), R6.1 |
| 2 | VCC | C4.1, SJ1.2, U3.1 (IN), U3.3 (EN) |
