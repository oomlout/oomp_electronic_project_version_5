# SparkFun 12-Bit Digital-to-Analog Converter Breakout - MCP4725 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J3 Qwiic_RA / J4 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J3.2 (Pin_2), J4.2 (Pin_2), JP1.2 (B), JP3.2 (B), R1.2, U2.3 (VDD) |
| 1 | GND | C1.2, D1.1 (K), J1.2 (Pin_2), J3.1 (Pin_1), J4.1 (Pin_1), JP2.1 (A), U2.2 (VSS) |
| 4 | SCL | J3.4 (Pin_4), J4.4 (Pin_4), R5.1, U2.5 (SCL) |
| 3 | SDA | J3.3 (Pin_3), J4.3 (Pin_3), R4.1, U2.4 (SDA) |

## J1 · DAC output

VOUT comes from U2 VOUT on the MCP4725. GND provides the reference.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, D1.1 (K), J2.1 (Pin_1), J3.1 (Pin_1), J4.1 (Pin_1), JP2.1 (A), U2.2 (VSS) |
| 1 | VOUT | U2.1 (VOUT) |
