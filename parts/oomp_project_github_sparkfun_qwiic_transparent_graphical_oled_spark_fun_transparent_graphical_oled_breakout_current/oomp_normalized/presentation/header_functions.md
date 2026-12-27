# Spark Fun Transparent Graphical OLED Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Selectable OLED bus

Check JP1 to JP4. SCLK/SCL and SDIN/SDA share the Qwiic pair. CS and DC/SA0 also reach U2.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, J1.2, J2.2, JP3.1, JP5.2, JP6.2, L1.P$1 (1), R3.2, R5.2, R6.2, U1.4 (~{SHDN}) and 2 more in the pin evidence |
| 5 | D~{C}/SA0 | JP2.2, R6.1, U2.P$10 (D~{C}/SA0) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, C7.2, C8.2, J1.1, J2.1, JP1.1, JP2.1, R2.1 and 16 more in the pin evidence |
| 4 | SCLK/SCL | J1.4, J2.4, R9.1, U2.P$13 (SCLK/SCL) |
| 3 | SDIN/SDA | J1.3, J2.3, JP4.2, R8.1, U2.P$14 (SDIN/SDA) |
| 6 | ~{CS} | JP1.2, R5.1, U2.P$8 (~{CS}) |

## J4 · OLED reset

RST reaches U2, R3 and C3.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RST} | C3.1, R3.1, U2.P$9 (~{RES}) |
