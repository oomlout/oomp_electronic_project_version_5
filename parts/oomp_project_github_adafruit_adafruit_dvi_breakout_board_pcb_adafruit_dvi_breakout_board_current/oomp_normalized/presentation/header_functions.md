# Adafruit DVI Breakout Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · DVI data and clock

TX0, TX1, TX2 and TXC each have positive and negative contacts alongside GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, U2.2 (GND), U2.5 (WP), X1.11 (TXC_SHIELD), X1.17 (GND), X1.2 (TX2_SHIELD), X1.5 (TX1_SHIELD), X1.8 (TX0_SHIELD), X1.P$1 (GND), X1.P$2 (GND), X1.P$3 (GND), X1.P$4 (GND) |
| 6 | GND | C1.2, U2.2 (GND), U2.5 (WP), X1.11 (TXC_SHIELD), X1.17 (GND), X1.2 (TX2_SHIELD), X1.5 (TX1_SHIELD), X1.8 (TX0_SHIELD), X1.P$1 (GND), X1.P$2 (GND), X1.P$3 (GND), X1.P$4 (GND) |
| 9 | GND | C1.2, U2.2 (GND), U2.5 (WP), X1.11 (TXC_SHIELD), X1.17 (GND), X1.2 (TX2_SHIELD), X1.5 (TX1_SHIELD), X1.8 (TX0_SHIELD), X1.P$1 (GND), X1.P$2 (GND), X1.P$3 (GND), X1.P$4 (GND) |
| 5 | TX0+ | R5.5 (2) |
| 4 | TX0- | R5.6 (2) |
| 8 | TX1+ | R2.7 (2) |
| 7 | TX1- | R2.8 (2) |
| 11 | TX2+ | R2.5 (2) |
| 10 | TX2- | R2.6 (2) |
| 2 | TXC+ | R5.7 (2) |
| 1 | TXC- | R5.8 (2) |

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 5.0V, SCL, SDA · connects to U2 24LC02BT-I/OT / X1 47151-0001

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C1.1, R1.2 (1), R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), U2.4 (VCC), X1.18 (+5V) |
| 3 | SCL | R1.4 (1), U2.1 (SCL), X1.15 (DCLK) |
| 2 | SDA | R1.3 (1), U2.3 (SDA), X1.16 (DDAT) |
