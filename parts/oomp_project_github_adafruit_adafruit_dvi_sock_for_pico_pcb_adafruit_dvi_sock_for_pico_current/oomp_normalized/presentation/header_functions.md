# Adafruit DVI Sock for Pico · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Display control

CEC and HPD expose control and hot-plug detection.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CEC | X2.13 (CEC) |
| 2 | HPD | X2.19 (HOTPLUG) |

## JP5 · Display utility and power

UTIL is available alongside +5V and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C19.1, C21.1, X2.18 (+5V) |
| 3 | GND | C19.2, C21.2, JP2.3, JP3.3, TP3.P$1, TP10.P$1, X2.11 (TXC_SHIELD), X2.17 (GND), X2.2 (TX2_SHIELD), X2.5 (TX1_SHIELD), X2.8 (TX0_SHIELD), X2.P$1 (GND) and 3 more in the pin evidence |
| 1 | UTIL | X2.14 (UTILITY) |

## JP2 · DVI clock and data 0

CKP and CKN carry the clock pair alongside D0P and D0N for the first data pair.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CKN | R15.8 (2), TP1.P$1 |
| 2 | CKP | R15.7 (2), TP2.P$1 |
| 4 | D0N | R15.6 (2), TP4.P$1 |
| 5 | D0P | R15.5 (2), TP5.P$1 |
| 3 | GND | C19.2, C21.2, JP3.3, JP5.3, TP3.P$1, TP10.P$1, X2.11 (TXC_SHIELD), X2.17 (GND), X2.2 (TX2_SHIELD), X2.5 (TX1_SHIELD), X2.8 (TX0_SHIELD), X2.P$1 (GND) and 3 more in the pin evidence |

## JP3 · DVI data 1 and 2

D1P and D1N expose the second data pair. D2P and D2N expose the third.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D1N | R14.8 (2), TP9.P$1 |
| 2 | D1P | R14.7 (2), TP8.P$1 |
| 4 | D2N | R14.6 (2), TP7.P$1 |
| 5 | D2P | R14.5 (2), TP6.P$1 |
| 3 | GND | C19.2, C21.2, JP2.3, JP5.3, TP3.P$1, TP10.P$1, X2.11 (TXC_SHIELD), X2.17 (GND), X2.2 (TX2_SHIELD), X2.5 (TX1_SHIELD), X2.8 (TX0_SHIELD), X2.P$1 (GND) and 3 more in the pin evidence |
