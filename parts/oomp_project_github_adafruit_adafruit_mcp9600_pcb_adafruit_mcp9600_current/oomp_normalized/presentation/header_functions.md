# Adafruit MCP9600 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, ALERT1, ALERT2, ALERT3, ALERT4, GND, SCL and more · connects to U1 MCP9600 / R2 10K

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADDR | R3.1, SJ1.1, SJ2.1, U1.P$16 (ADDR) |
| 5 | ALERT1 | U1.P$11 (ALRT1) |
| 4 | ALERT2 | U1.P$12 (ALRT2) |
| 3 | ALERT3 | U1.P$14 (ALRT3) |
| 2 | ALERT4 | U1.P$15 (ALRT4) |
| 8 | GND | R4.2, R7.2, U1.P$1 (GND), U1.P$10 (GND), U1.P$13 (GND), U1.P$17 (GND), U1.P$18 (GND), U1.P$3 (GND), U1.P$5 (GND), U1.P$6 (GND), U1.P$7 (GND), U1.P$9 (GND) and 1 more in the pin evidence |
| 7 | SCL | R2.1, U1.P$19 (SCL) |
| 6 | SDA | R1.1, U1.P$20 (SDA) |
| 9 | VIN | R1.2, R2.2, R3.2, U1.P$8 (VDD) |
