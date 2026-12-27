# LSM303 breakout board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Motion bus

SCL and SDA cross Q1 and Q2. SA0 and DRDY reach U1 directly.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DRDY | U1.18 (DRDY_M) |
| 4 | SA0 | SJ1.2, U1.4 (SA0_A) |
| 1 | SCL | Q1.3 (D), R3.1 |
| 2 | SDA | Q2.3 (D), R4.1 |

## JP5 · Power and alerts

VCC and ground feed the regulators. INT1 and INT2 reach U1 directly.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.C (-), C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, SJ1.3, U1.1 (GND), U1.17 (GND), U1.2 (GND), U1.28 (GND) and 3 more in the pin evidence |
| 4 | INT1 | U1.26 (INT1) |
| 3 | INT2 | U1.27 (INT2) |
| 1 | VCC | R3.2, R4.2, U2.1 (IN), U2.3 (EN), U3.1 (IN), U3.3 (EN) |
