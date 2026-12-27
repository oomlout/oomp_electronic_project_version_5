# Adafruit STMPE610 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Touch controller

MODE selects SCL/SDA or SCLK and CS with A0/MISO and MOSI. GPIO2, GPIO3 and INT reach U1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C1.1, Q1.1 (G), Q2.1 (G), R1.2, R4.1, R5.2, U1.P$14 (VIO), U1.P$6 (VCC), U2.5 (OUT) |
| 1 | +5V | C2.1, R2.2, R3.1, U2.1 (IN), U2.3 (EN) |
| 8 | A0 | R6.2, U1.P$3 (A0/MISO) |
| 2 | GND | C1.2, C2.2, R6.1, U1.P$10 (GND), U2.2 (GND) |
| 5 | GPIO2 | U1.P$11 (IN2/GPIO2) |
| 4 | GPIO3 | U1.P$12 (IN3/GPIO3) |
| 9 | INT | U1.P$2 (INT) |
| 6 | MODE | U1.P$9 (MODE) |
| 7 | MOSI_5V | D1.C |
| 10 | SCL_5V | Q1.3 (D), R2.1 |
| 11 | SDA_5V | Q2.3 (D), R3.2 |

## JP4 · Panel +

X+ and Y+ share U1 and U$7.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | X+ | U$7.1 (4), U1.P$13 (X+) |
| 2 | Y+ | U$7.2 (3), U1.P$15 (Y+) |

## JP5 · Panel -

X- and Y- share U1 and U$7.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | X- | U$7.3 (2), U1.P$16 (X-) |
| 1 | Y- | U$7.4 (1), U1.P$1 (Y-) |
