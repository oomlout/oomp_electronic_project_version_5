# Spark Fun Thermocouple Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Thermocouple SPI, DNP

DNP header. Pins 1–4 carry GND, VCC, SCK and U1 serial output. Pin 5 is open. Pin 6 is CS with R1 to VCC.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, U1.1 (GND) |
| 4 | Net-(U1-(MI)SO) | U1.7 ((MI)SO) |
| 3 | Net-(U1-SCK) | U1.5 (SCK) |
| 6 | Net-(U1-~{CS}) | R1.1, U1.6 (~{CS}) |
| 2 | VCC | C1.1, R1.2, U1.4 (VCC) |
| 5 | unconnected-(JP1-Pad5) | — |
