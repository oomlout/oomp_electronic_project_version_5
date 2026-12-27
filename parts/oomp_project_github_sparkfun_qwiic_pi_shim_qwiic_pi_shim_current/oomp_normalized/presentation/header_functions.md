# Qwiic Pi SHIM · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J9 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, NC, SCL, SDA · connects to J1 Qwiic Right Angle

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C1.1, U2.1 (IN), U2.3 (EN) |
| 4 | 5V | C1.1, U2.1 (IN), U2.3 (EN) |
| 6 | GND | C1.2, C3.2, J1.1, U2.2 (GND) |
| 1 | NC | — |
| 5 | SCL | J1.4 |
| 3 | SDA | J1.3 |
