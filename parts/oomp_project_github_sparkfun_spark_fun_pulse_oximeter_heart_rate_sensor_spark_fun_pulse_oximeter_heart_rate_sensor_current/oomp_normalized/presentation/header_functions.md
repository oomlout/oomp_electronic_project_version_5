# Spark Fun Pulse Oximeter Heart Rate Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U2 separates HOST and SNSR buses. U1 is only on SNSR. U$2 has a 5V node.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, HOST_SCL, HOST_SDA, ~{RST} · connects to U2 MAX32664GWEA / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, I2C0.2, J1.2, J2.2, L1.1, U$2.2 (EN), U$2.3 (VIN), U3.1 (IN), U3.3 (EN) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, J1.1, J2.1, R4.1, U$2.4 (AGND), U$2.8 (PGND) and 4 more in the pin evidence |
| 4 | HOST_SCL | J1.4, J2.4, R7.1, U2.10 (SLAVE_SCL) |
| 3 | HOST_SDA | J1.3, J2.3, R6.1, U2.9 (SLAVE_SDA) |
| 5 | ~{RST} | U2.12 (~{RST}) |

## J4 · Control and status

Use the control or status pins · Exposes ~{MFIO} · connects to U2 MAX32664GWEA

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{MFIO} | U2.16 (~{MFIO}) |
