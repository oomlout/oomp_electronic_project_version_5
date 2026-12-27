# Spark Fun Blynk Board ESP8266 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP11 · U0TXO contact

DNP. U0TXO shares the clip pad at JP10. Pair with JP9 for serial.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | U0TXO | JP10.1@2 (1), U2.26 (U0TXD), U4.4 (RXD) |

## JP13 · GPIO5 contact

DNP. GPIO5 shares the clip pad at JP12.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO5 | D3.A, JP12.1@2 (1), U2.24 (GPIO5) |

## JP17 · GPIO12 contact

DNP. GPIO12 shares the clip pad at JP16.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO12 | JP16.1@2 (1), U2.10 (MTDI/SPIQ/GPIO12) |

## JP19 · GPIO13 contact

DNP. GPIO13 shares the clip pad at JP18.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO13 | JP18.1@2 (1), U2.12 (MTCK/SPID/GPIO13) |

## JP21 · ADC-IN contact

DNP. ADC-IN shares the clip pad at JP20.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADC-IN | IC1.3 (+IN), JP20.1@2 (1) |

## JP23 · GPIO15 contact

DNP. GPIO15 shares the clip pad at JP22.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO15 | JP22.1@2 (1), R20.2, U2.13 (MTDO/SPICS/GPIO15) |

## JP25 · GPIO16 contact

DNP. GPIO16 shares the clip pad at JP24.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO16 | JP24.1@2 (1), U2.8 (XPD_DCDC/GPIO16) |

## JP27 · 0/BUTTON contact

DNP. 0/BUTTON shares the clip pad at JP26.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0/BUTTON | JP26.1@2 (1), Q3.3 (C), R19.1, S1.1, S1.2 (1), U2.15 (SPICS2/GPIO0) |

## JP28 · Reset contact

DNP. RESET reaches U2.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RESET | Q2.3 (C), R10.1, U2.32 (EXT_RSTB) |

## JP3 · VIN contact

DNP. VIN shares the clip pad at JP2.

[Highlight B51](functional_blocks.html#B51) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | C7.1, D2.C, JP2.1@2 (1), Q1.2 (S), U3.1 (IN), U3.3 (EN) |

## JP30 · Sensor bus

DNP. 2/SDA and 14/SCL reach U6 alongside VCC and ground.

[Highlight B52](functional_blocks.html#B52) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 2/SDA | JP29.1, R15.1, U2.14 (GPIO2), U6.DATA |
| 4 | 14/SCL | JP29.4, R16.1, U2.9 (MTMS/SPICLK/GPIO14), U6.SCK |
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 37 more in the pin evidence |
| 2 | VCC | C1.1, C2.1, C5.1, C9.1, C10.1, C17.1, C18.1, D4.1 (VDD), IC1.8 (V+), JP4.1@2 (1), JP5.1, JP29.2 and 16 more in the pin evidence |

## JP5 · VCC contact

DNP. VCC shares the clip pad at JP4.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.1, C2.1, C5.1, C9.1, C10.1, C17.1, C18.1, D4.1 (VDD), IC1.8 (V+), JP4.1@2 (1), JP29.2, JP30.2 and 16 more in the pin evidence |

## JP7 · GND contact

DNP. GND shares the clip pad at JP6.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 37 more in the pin evidence |

## JP9 · U0RXI contact

DNP. U0RXI shares the clip pad at JP8. Pair with JP11 for serial.

[Highlight B55](functional_blocks.html#B55) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | U0RXI | JP8.1@2 (1), U2.25 (U0RXD), U4.20 (TXD) |
