# Qwiic KX13 X · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Motion bus

Clock and data share SCL/SCLK and SDA/SDI. CS and ADR/SDO support the alternate SPI interface.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, I2C0.2, J2.2, J4.2, PWR0.2, R2.2, R4.2, U1.3 (VDDIO), U1.7 (VDD) |
| 5 | ADR/SDO | ADR0.2, U1.1 (ADR/SDO) |
| 1 | GND | ADR0.1, C1.2, C4.2, D1.C, J2.1, J4.1, TRIG0.2, U1.8 (GND), U1.9 (GND) |
| 4 | SCL/SCLK | J2.4, J4.4, R7.1, U1.12 (SCL/SCLK) |
| 3 | SDA/SDI | J2.3, J4.3, R1.1, U1.2 (SDA/SDI) |
| 6 | ~{CS} | R2.1, U1.10 (~{CS}) |

## J1 · Motion alerts

INT1 and INT2 come directly from U1. Check TRIG0 before driving TRIG.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT1 | U1.5 (INT1) |
| 3 | INT2 | U1.6 (INT2) |
| 1 | TRIG | TRIG0.1, U1.4 (TRIG) |
