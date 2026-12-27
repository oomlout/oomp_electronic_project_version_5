# Spark Fun MS5803 14 BA Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + SPI access

Exposes 3.3V, AD/CS, GND, PS, SCL/SCLK, SDA/SDI, SDO · connects to U1 MS5803-14BA / R1 2.2k

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, R3.2, R4.2, SJ1.2, U1.5 (VDD) |
| 6 | AD/CS | R4.1, SJ2.2, U1.3 (AD/CS) |
| 1 | GND | C1.2, SJ2.1, SJ3.1, U1.2 (GND) |
| 7 | PS | R3.1, SJ3.2, U1.6 (PS) |
| 4 | SCL/SCLK | R1.1, U1.1 (SCL/SCLK) |
| 3 | SDA/SDI | R2.1, U1.7 (SDA/SDI) |
| 5 | SDO | U1.8 (SDO) |
