# Qwiic Distance Sensor VL53 L1 X · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, I2C0.2, J2.2, J4.2, JP9.2, R2.2, R3.2, U2.1 (VCC), U2.11 (VCC) |
| 1 | GND | C1.2, C4.2, D1.C, J2.1, J4.1, U2.12 (GND), U2.2 (GND), U2.3 (GND), U2.4 (GND), U2.6 (GND) |
| 4 | SCL | J2.4, J4.4, R5.1, U2.10 (SCL) |
| 3 | SDA | J2.3, J4.3, R4.1, U2.9 (SDA) |

## J1 · Sensor shutdown

SHUT exposes the distance sensor shutdown line.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{SHUT} | R2.1, U2.5 (~{SHUT}) |

## J5 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U2 VL53L1X

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R1.1, U2.7 (~{INT}) |
