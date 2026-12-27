# Adafruit HX711 ADC Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · HX711 control

SCLK and DATAOUT reach X3. RATE also reaches R8. Check SJ1 before feeding both rails.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DATAOUT | X3.12 (DATAOUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.1, JP2.6, R6.2, SW1.A (O), X3.14 (XIN), X3.5 (AGND) |
| 6 | RATE | R8.1, X3.15 (RATE) |
| 4 | SCLK | X3.11 (SCLK) |
| 1 | V+ | C1.1, C3.1, Q1.2 (E), SJ1.2, SW1.C (S), X3.1 (VSUP) |
| 2 | VDDIO | C2.1, SJ1.1, X3.16 (DVDD) |
