# SparkFun Qwiic OLED Display (1.5 in., 128x128) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Selectable OLED bus

SCL/SCK and SDA/SDI reach J4 and both Qwiic ports. D/C, CS and RST reach J4. Check JP6, JP7 and JP2.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, J1.2 (Pin_2), J2.2 (Pin_2), J4.21 (Pin_21), JP1.2 (B), JP2.2 (B), JP3.2 (B), JP7.2 (B), L1.1, R10.1, U5.4 (~{SHDN}) and 1 more in the pin evidence |
| 7 | D/C | J4.13 (Pin_13), JP3.1 (A), R7.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J4.1 (Pin_1), J4.11 (Pin_11), J4.12 (Pin_12), J4.17 (Pin_17) and 13 more in the pin evidence |
| 4 | SCL/SCK | J1.4 (Pin_4), J2.4 (Pin_4), J4.10 (Pin_10), R5.2 |
| 3 | SDA/SDI | J1.3 (Pin_3), J2.3 (Pin_3), J4.9 (Pin_9), R4.1 |
| 5 | ~{CS} | J4.15 (Pin_15) |
| 6 | ~{RST} | J4.14 (Pin_14) |
