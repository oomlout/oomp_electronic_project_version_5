# Adafruit DS3502 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Pot control

SCL and SDA reach the DS3502. A0 and A1 select the address.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R5.7 (2), SJ1.1, U$1.5 (A0) |
| 6 | A1 | R5.8 (2), SJ2.1, U$1.4 (A1) |
| 2 | GND | C1.2, C2.2, CONN1.1 (GND), CONN2.1 (GND), R1.2, R5.1, R5.2 (1), U$1.2 (GND) |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), R5.4 (1), U$1.10 (SCL) |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), R5.3 (1), U$1.1 (SDA) |
| 1 | VCC | C1.1, CONN1.2 (V+), CONN2.2 (V+), D1.A, R5.5 (2), R5.6 (2), SJ1.2, SJ2.2, U$1.3 (VCC) |

## JP1 · Pot terminals

RL, RW and RH are the ends and wiper. Pin 4 feeds VBIAS. Check SJ3 before tying RH to V+.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | RH | SJ3.2, U$1.6 (RH) |
| 1 | RL | U$1.8 (RL) |
| 2 | RW | U$1.7 (RW) |
| 4 | V+ | C2.1, SJ3.1, U$1.9 (VBIAS) |
