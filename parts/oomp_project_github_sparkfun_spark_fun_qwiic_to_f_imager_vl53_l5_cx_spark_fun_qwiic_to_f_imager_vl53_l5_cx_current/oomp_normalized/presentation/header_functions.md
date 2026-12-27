# Spark Fun Qwiic To F Imager VL53 L5 CX · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | J2.2, J4.2, JP7.2, JP8.2 |
| 1 | GND | C1.2, C4.2, D1.C, J2.1, J4.1, R6.2, U1.A2 (GND), U1.A6 (GND), U1.A7 (GND), U1.B4 (GND), U1.C1 (GND), U1.C6 (GND) and 1 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, R5.1, U1.C4 (SCL) |
| 3 | SDA | J2.3, J4.3, R4.1, U1.C3 (SDA) |

## J1 · Low-power control

LP exposes the low-power control on the distance sensor.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{LP} | R2.1, U1.A5 (~{LP}) |

## J5 · Control and status

Use the control or status pins · Exposes INT · connects to U1 VL53L5CX

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | R1.1, U1.A3 (INT) |

## J6 · Control and status

Use the control or status pins · Exposes RST · connects to U1 VL53L5CX

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RST | R6.1, U1.A1 (I2C_RST) |

## J7 · Power rails

Exposes VDDIO

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDDIO | C4.1, I2C0.2, JP8.3, JP9.2, R2.2, R7.2, U1.A4 (IOVDD) |

## J8 · Power rails

Exposes VDDA

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDDA | C1.1, JP8.1, U1.B1 (AVDD), U1.B7 (AVDD) |
