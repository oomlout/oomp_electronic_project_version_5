# Adafruit OLED 128x32 Mono · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · OLED serial control

SCLK_5V, SDIN_5V, CS_5V, DC_5V and RES_5V reach U1. VIN feeds U2.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C3.2 (P$2), C4.2 (P$2), C8.1 (P$1), LCD1.5 (VBAT), LCD1.7 (VDD), U1.1 (VCC), U2.5 (OUT) |
| 1 | CS_5V | U1.14 (6A) |
| 3 | DC_5V | U1.9 (4A) |
| 8 | GND | C3.1 (P$1), C4.1 (P$1), C5.1 (P$1), C6.1 (P$1), C7.2 (P$2), C8.2 (P$2), LCD1.6 (VSS), R1.1, U1.8 (GND), U2.2 (GND) |
| 2 | RES_5V | U1.11 (5A) |
| 4 | SCLK_5V | U1.7 (3A) |
| 5 | SDIN_5V | U1.5 (2A) |
| 6 | VIN | C7.1 (P$1), U2.1 (IN), U2.3 (EN) |
