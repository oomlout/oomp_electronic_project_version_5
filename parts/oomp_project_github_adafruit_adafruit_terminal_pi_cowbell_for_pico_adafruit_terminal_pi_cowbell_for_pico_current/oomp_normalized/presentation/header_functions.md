# Adafruit Terminal Pi Cowbell for Pico · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

IO0–15 reach CB1 and terminal groups JP3/4.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 12 more in the pin evidence |
| 18 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 12 more in the pin evidence |
| 3 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 12 more in the pin evidence |
| 8 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 12 more in the pin evidence |
| 1 | IO0 | CB1.1 (GPIO0), JP3.1 |
| 2 | IO1 | CB1.2 (GPIO1), JP3.2 |
| 4 | IO2 | CB1.4 (GPIO2), JP3.4 |
| 5 | IO3 | CB1.5 (GPIO3), JP3.5 |
| 6 | IO4 | CB1.6 (GPIO4), CONN1.3 (SDA), JP3.6 |
| 7 | IO5 | CB1.7 (GPIO5), CONN1.4 (SCL), JP3.7 |
| 9 | IO6 | CB1.9 (GPIO6), JP3.9 |
| 10 | IO7 | CB1.10 (GPIO7), JP3.10 |
| 11 | IO8 | CB1.11 (GPIO8), JP4.1 |
| 12 | IO9 | CB1.12 (GPIO9), JP4.2 |
| 14 | IO10 | CB1.14 (GPIO10), JP4.4 |
| 15 | IO11 | CB1.15 (GPIO11), JP4.5 |
| 16 | IO12 | CB1.16 (GPIO12), JP4.6 |
| 17 | IO13 | CB1.17 (GPIO13), JP4.7 |
| 19 | IO14 | CB1.19 (GPIO14), JP4.9 |
| 20 | IO15 | CB1.20 (GPIO15), JP4.10 |

## JP2 · Pico I/O and power

IO16–22, AD0–2, VREF, reset and supply contacts fan out from CB1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | CB1.36 (3.3V), CONN1.2 (V+), JP5.6 |
| 10 | AD0 | CB1.31 (GPIO26/AD0), JP5.1 |
| 9 | AD1 | CB1.32 (GPIO27/AD1), JP5.2 |
| 7 | AD2 | CB1.34 (GPIO28/AD2), JP5.4 |
| 13 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 12 more in the pin evidence |
| 18 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 12 more in the pin evidence |
| 3 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 12 more in the pin evidence |
| 8 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 12 more in the pin evidence |
| 20 | IO16 | CB1.21 (GPIO16), JP6.1 |
| 19 | IO17 | CB1.22 (GPIO17), JP6.2 |
| 17 | IO18 | CB1.24 (GPIO18), JP6.4 |
| 16 | IO19 | CB1.25 (GPIO19), JP6.5 |
| 15 | IO20 | CB1.26 (GPIO20), JP6.6 |
| 14 | IO21 | CB1.27 (GPIO21), JP6.7 |
| 12 | IO22 | CB1.29 (GPIO22), JP6.9 |
| 1 | VBUS | CB1.40 (VBUS), JP5.10 |
| 6 | VREF | CB1.35 (ADC_VREF), JP5.5 |
| 2 | VSYS | CB1.39 (VSYS), JP5.9 |
| 4 | ~{EN} | CB1.37 (3.3V_EN), JP5.7 |
| 11 | ~{RESET} | CB1.30 (/RUN), JP6.10, SW1.2 (S) |

## CB1 · Pico terminal adapter

IO0 to IO22 and AD0 to AD2 reach terminal rows alongside VREF, VBUS and VSYS.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/picowbell`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 36 | 3.3V | CONN1.2 (V+), JP2.5, JP5.6 |
| 31 | AD0 | JP2.10, JP5.1 |
| 32 | AD1 | JP2.9, JP5.2 |
| 34 | AD2 | JP2.7, JP5.4 |
| 13 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 18 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 23 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 28 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 3 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 33 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 38 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 8 | GND | CONN1.1 (GND), JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP3.3, JP3.8, JP4.3 and 8 more in the pin evidence |
| 1 | IO0 | JP1.1, JP3.1 |
| 2 | IO1 | JP1.2, JP3.2 |
| 4 | IO2 | JP1.4, JP3.4 |
| 5 | IO3 | JP1.5, JP3.5 |
| 6 | IO4 | CONN1.3 (SDA), JP1.6, JP3.6 |
| 7 | IO5 | CONN1.4 (SCL), JP1.7, JP3.7 |
| 9 | IO6 | JP1.9, JP3.9 |
| 10 | IO7 | JP1.10, JP3.10 |
| 11 | IO8 | JP1.11, JP4.1 |
| 12 | IO9 | JP1.12, JP4.2 |
| 14 | IO10 | JP1.14, JP4.4 |
| 15 | IO11 | JP1.15, JP4.5 |
| 16 | IO12 | JP1.16, JP4.6 |
| 17 | IO13 | JP1.17, JP4.7 |
| 19 | IO14 | JP1.19, JP4.9 |
| 20 | IO15 | JP1.20, JP4.10 |
| 21 | IO16 | JP2.20, JP6.1 |
| 22 | IO17 | JP2.19, JP6.2 |
| 24 | IO18 | JP2.17, JP6.4 |
| 25 | IO19 | JP2.16, JP6.5 |
| 26 | IO20 | JP2.15, JP6.6 |
| 27 | IO21 | JP2.14, JP6.7 |
| 29 | IO22 | JP2.12, JP6.9 |
| 40 | VBUS | JP2.1, JP5.10 |
| 35 | VREF | JP2.6, JP5.5 |
| 39 | VSYS | JP2.2, JP5.9 |
| 37 | ~{EN} | JP2.4, JP5.7 |
| 30 | ~{RESET} | JP2.11, JP6.10, SW1.2 (S) |
