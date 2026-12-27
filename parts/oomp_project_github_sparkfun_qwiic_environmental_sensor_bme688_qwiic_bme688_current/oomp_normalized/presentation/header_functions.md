# Qwiic BME688 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Optional BME688 bus

NO_POP. SCL/SCK and SDI/SDA reach both Qwiic ports. CSB and SDO have mode and address links.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C2.1, CSB0.1, I2C0.2, J2.2, J4.2, LED0.2, R4.2, U1.6 (VDDIO), U1.8 (VDD) |
| 4 | GND | ADR0.3, C1.2, C2.2, D1.C, J2.1, J4.1, U1.1 (GND), U1.7 (GND) |
| 1 | SCL/SCK | J2.4, J4.4, R2.1, U1.4 (SCK) |
| 2 | SDI/SDA | J2.3, J4.3, R1.1, U1.3 (SDI) |
| 6 | SDO | ADR0.2, U1.5 (SDO) |
| 5 | ~{CSB} | CSB0.2, U1.2 (~{CSB}) |
