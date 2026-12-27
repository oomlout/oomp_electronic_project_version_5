# Spark Fun Air Quality ENS160 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, PICO/SDA, POCI/ADDR, SCLK/SCL, ~{CS}, ~{INT} · connects to U2 ENS-160 / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, I2C_PU0.2, J1.2, J2.2, R3.2, R4.2, R6.2, R8.2, U1.1 (IN), U2.P5 (VDDIO) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, J1.1, J2.1, LED0.1, R7.1, U1.2 (GND), U2.P8 (GND), U2.P9 (GND) |
| 3 | PICO/SDA | J1.3, J2.3, R2.1, U2.P1 (PICO/SDA) |
| 5 | POCI/ADDR | ADDR0.2, U2.P3 (POCI/ADDR) |
| 4 | SCLK/SCL | J1.4, J2.4, R1.1, U2.P2 (SCLK/SCL) |
| 6 | ~{CS} | R6.1, U2.P7 (~{CS}) |
| 7 | ~{INT} | U2.P6 (~{INT}) |
