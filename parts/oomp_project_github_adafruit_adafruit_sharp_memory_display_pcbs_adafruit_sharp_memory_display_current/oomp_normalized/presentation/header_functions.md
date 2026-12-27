# Adafruit Sharp Memory Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Memory LCD serial

SCLK, SI and SCS feed U1 along with EXTMODE, DISP and EXTCOMIN. U1 uses 3.3V despite _5V labels.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1 (P$1), C5.1 (P$1), FB1.1 (P$1), IC1.P$7 (VDD), R1.1, U1.1 (VCC), U2.5 (OUT) |
| 8 | DISP_5V | R1.2, U1.11 (5A) |
| 9 | EXTCOMIN_5V | R2.1, U1.9 (4A) |
| 7 | EXTMODE_5V | R3.2, U1.14 (6A) |
| 3 | GND | C1.2 (P$2), C3.2 (P$2), C4.2 (P$2), C5.2 (P$2), FB2.1 (P$1), IC1.P$9 (VSS), R2.2, R3.1, U1.8 (GND), U2.2 (GND) |
| 4 | SCLK_5V | U1.3 (1A) |
| 6 | SCS_5V | U1.7 (3A) |
| 5 | SI_5V | U1.5 (2A) |
| 1 | VIN | C4.1 (P$1), U2.1 (IN), U2.3 (EN) |
