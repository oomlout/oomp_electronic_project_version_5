# Spark Fun Pressure Breakout MPL115 A1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pressure SPI and shutdown

Pins 1–7 carry SHDN, CSN, DOUT, DIN, SCLK, GND and VDD. CSN, DOUT and DIN use U1 pins 5–7.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CSN | U1.5 (RST/CS) |
| 4 | DIN | U1.7 (SDA/DIN) |
| 3 | DOUT | U1.6 (NC/DOUT) |
| 6 | GND | C1.2, C2.2, U1.3 (GND) |
| 5 | SCLK | U1.8 (SCLK) |
| 1 | SHDN | U1.4 (SHDN) |
| 7 | VDD | C2.1, U1.1 (VDD) |
