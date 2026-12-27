# CCS811 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · Interrupt and wake

NINT and NWAKE bring out the CCS811 interrupt and wake controls.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | NINT | R1.1, U2.3 (nINT) |
| 2 | NWAKE | R6.2, U2.7 (nWAKE) |

## K2 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, SCL5, SDA5 · connects to U1 NMOS-DUAL / R4 10k

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP1.2, JP4.2, JP5.1 |
| 1 | GND | C1.1, C2.1, C3.1, K3.4 (GND), K3.5 (SHIELD), K4.4 (GND), K4.5 (SHIELD), R5.1, R6.1, U2.11 (GND), U3.2 (GND) |
| 4 | SCL5 | R4.2, U1.3 (D1) |
| 3 | SDA5 | R7.1, U1.6 (D2) |
