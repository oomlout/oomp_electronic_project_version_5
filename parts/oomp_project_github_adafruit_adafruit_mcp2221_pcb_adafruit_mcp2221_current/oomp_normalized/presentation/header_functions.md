# Adafruit MCP2221 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, GND, SCL, SDA, ~{RST} · connects to IC1 MCP2221_ML / CONN1 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C9.1, C10.1, SJ1.1, U2.5 (OUT) |
| 1 | +5V | C1.1, SJ1.3, U2.1 (IN), U2.3 (EN), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |
| 2 | GND | C1.2, C2.2, C6.2, C9.2, C10.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.13 (VSS), LED1.C, R1.3 (1), R1.5 (2) and 3 more in the pin evidence |
| 5 | SCL | CONN1.4 (SCL), IC1.9 (SCL), R1.1 |
| 6 | SDA | CONN1.3 (SDA), IC1.8 (SDA), R1.2 (1) |
| 4 | ~{RST} | IC1.3 (~{RST}) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes GP0, GP1, GP2, GP3, RX, TX · connects to IC1 MCP2221_ML

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GP0 | IC1.1 (GP0) |
| 5 | GP1 | IC1.2 (GP1) |
| 4 | GP2 | IC1.6 (GP2) |
| 3 | GP3 | IC1.7 (GP3) |
| 1 | RX | IC1.4 (RX) |
| 2 | TX | IC1.5 (TX) |
