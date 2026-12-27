# Spark Fun Gyro Breakout L3 G4200 D · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CS, GND, INT1, INT2, SCL, SDA, SDO and more · connects to U1 L3G4200D / R3 10k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | CS | SJ2.1, U1.5 (CS) |
| 1 | GND | C1.2, C2.2, C3.2, R1.1, SJ1.3, U1.10 (RSVDG), U1.11 (RSDVG), U1.12 (RSVDG), U1.13 (GND), U1.8 (RSVDG), U1.9 (RSVDG) |
| 8 | INT1 | U1.7 (INT1) |
| 7 | INT2 | U1.6 (INT2) |
| 3 | SCL | R3.1, U1.2 (SCL) |
| 4 | SDA | R2.1, U1.3 (SDA/SDI) |
| 5 | SDO | SJ1.2, U1.4 (SDO) |
| 2 | VCC | C1.1, C2.1, R2.2, R3.2, SJ1.1, SJ2.2, U1.1 (VDDIO), U1.15 (RSVDV), U1.16 (VDD) |
