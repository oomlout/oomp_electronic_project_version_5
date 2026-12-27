# RTC Module · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 SMD / J2 SMD

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, J1.2, J2.2, R3.2, R4.2, R7.2, SJ2.2, U2.1 (VCC) |
| 1 | GND | BT1.GND (-), C1.-, C2.2, C3.2, C4.2, J1.1, J2.1, U2.6 (GND), U2.9 (WDI) |
| 4 | SCL | J1.4, J2.4, R1.1, U2.4 (SCL) |
| 3 | SDA | J1.3, J2.3, R2.1, U2.5 (SDA) |

## J4 · Control and status

Use the control or status pins · Exposes PSW, ~{INT}, ~{RST} · connects to U2 RV-1805

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | PSW | R7.1, U2.8 (PSW) |
| 2 | ~{INT} | R3.1, U2.3 (CLK/~{INT}) |
| 1 | ~{RST} | R4.1, U2.10 (~{RST}) |
