# Haptic Motor Driver DRV2605 L · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Actuator output

Pins 1 and 2 connect directly to U1 OUT- and OUT+ respectively.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(U1-OUT+) | U1.P$7 (OUT+) |
| 1 | Net-(U1-OUT-) | U1.P$9 (OUT-) |

## JP1 · Haptic control

EN and IN/TRIG reach U1. SCL and SDA have pull paths via R1 and R2 to I2C0. Pins 5–6 are VCC and GND.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C3.2, U1.P$8 (GND) |
| 1 | Net-(U1-EN) | U1.P$5 (EN) |
| 2 | Net-(U1-IN/TRIG) | U1.P$4 (IN/TRIG) |
| 3 | Net-(U1-SCL) | R1.1, U1.P$2 (SCL) |
| 4 | Net-(U1-SDA) | R2.1, U1.P$3 (SDA) |
| 5 | VCC | C1.1, I2C0.2, U1.P$10 (VDD), U1.P$6 (VDD/NC) |
