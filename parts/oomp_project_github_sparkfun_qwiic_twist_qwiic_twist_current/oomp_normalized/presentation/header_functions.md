# Qwiic Twist · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, INT0.2, J2.2, J4.2, J7.2, JP9.2, R3.2, R4.2, R7.1, R8.2, SW1.5 (+), U4.1 (VCC) |
| 1 | GND | C1.2, C2.2, C3.2, D1.C, J2.1, J4.1, J7.6, JP7.1, R1.1, R10.1, SW1.C, U4.14 (GND) |
| 4 | SCL | J2.4, J4.4, J7.3, R2.1, U4.9 ((SCL/SCK/A4)4) |
| 3 | SDA | J2.3, J4.3, J7.4, R6.1, U4.7 ((RX/SDA/MOSI/A6)~{6}) |

## J10 · Control and status

Use the control or status pins · Exposes ~{RST} · connects to J7 ISP / R8 10k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RST} | J7.5, R8.1, U4.4 ((~{RESET})11) |

## J5 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U4 ATTINY84-ARDUINO

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R11.1, U4.13 ((A0)0) |
