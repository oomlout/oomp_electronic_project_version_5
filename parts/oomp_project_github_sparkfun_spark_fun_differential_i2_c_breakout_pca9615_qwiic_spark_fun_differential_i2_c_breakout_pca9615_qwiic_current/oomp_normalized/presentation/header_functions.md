# Spark Fun Differential I2 C Breakout PCA9615 Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Local I²C

SCL and SDA reach U1 and both Qwiic sockets. JP2 controls the 4.7k pull-ups to VDD_A.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, J1.1, J2.1, J4.1, JP4.1, R3.1, R6.1, U1.5 (GND) |
| 4 | SCL | J1.4, J2.4, R7.1, U1.4 (SCL) |
| 3 | SDA | J1.3, J2.3, R8.1, U1.2 (SDA) |
| 2 | VDD_A | C1.1, C3.1, J1.2, J2.2, JP1.1, JP2.2, U1.1 (VDDA) |

## J5 · Bus enable

EN reaches the PCA9615 enable pin.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | U1.3 (EN) |

## J4 · Cable rail

VDD_B and GND serve the differential side. Check JP1, JP3 and JP4 before feeding power.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, J1.1, J2.1, J6.1 (GND), JP4.1, R3.1, R6.1, U1.5 (GND) |
| 2 | VDD_B | C2.1, C4.1, JP1.2, JP3.1, R1.2, R4.2, U1.10 (VDDB) |
