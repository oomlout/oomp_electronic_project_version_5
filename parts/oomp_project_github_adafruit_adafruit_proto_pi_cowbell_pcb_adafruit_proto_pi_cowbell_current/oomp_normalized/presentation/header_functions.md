# Adafruit Proto Pi Cowbell · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, IO0, IO1, IO2, IO3, IO4, IO5 and more · connects to CB1 PICOWBELL_THM / CONN1 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 4 more in the pin evidence |
| 18 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 4 more in the pin evidence |
| 3 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 4 more in the pin evidence |
| 8 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP2.13, JP2.18, JP2.3 and 4 more in the pin evidence |
| 1 | IO0 | CB1.1 (GPIO0) |
| 2 | IO1 | CB1.2 (GPIO1) |
| 4 | IO2 | CB1.4 (GPIO2) |
| 5 | IO3 | CB1.5 (GPIO3) |
| 6 | IO4 | CB1.6 (GPIO4), CONN1.3 (SDA) |
| 7 | IO5 | CB1.7 (GPIO5), CONN1.4 (SCL) |
| 9 | IO6 | CB1.9 (GPIO6) |
| 10 | IO7 | CB1.10 (GPIO7) |
| 11 | IO8 | CB1.11 (GPIO8) |
| 12 | IO9 | CB1.12 (GPIO9) |
| 14 | IO10 | CB1.14 (GPIO10) |
| 15 | IO11 | CB1.15 (GPIO11) |
| 16 | IO12 | CB1.16 (GPIO12) |
| 17 | IO13 | CB1.17 (GPIO13) |
| 19 | IO14 | CB1.19 (GPIO14) |
| 20 | IO15 | CB1.20 (GPIO15) |

## JP2 · Analog signals + Digital I/O

Exposes 3.3V, AD0, AD1, AD2, GND, IO16, IO17 and more · connects to CB1 PICOWBELL_THM / SW1 RA Tact

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | CB1.36 (3.3V), CONN1.2 (V+) |
| 10 | AD0 | CB1.31 (GPIO26/AD0) |
| 9 | AD1 | CB1.32 (GPIO27/AD1) |
| 7 | AD2 | CB1.34 (GPIO28/AD2) |
| 13 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 4 more in the pin evidence |
| 18 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 4 more in the pin evidence |
| 3 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 4 more in the pin evidence |
| 8 | GND | CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND), JP1.13, JP1.18, JP1.3 and 4 more in the pin evidence |
| 20 | IO16 | CB1.21 (GPIO16) |
| 19 | IO17 | CB1.22 (GPIO17) |
| 17 | IO18 | CB1.24 (GPIO18) |
| 16 | IO19 | CB1.25 (GPIO19) |
| 15 | IO20 | CB1.26 (GPIO20) |
| 14 | IO21 | CB1.27 (GPIO21) |
| 12 | IO22 | CB1.29 (GPIO22) |
| 1 | VBUS | CB1.40 (VBUS) |
| 6 | VREF | CB1.35 (ADC_VREF) |
| 2 | VSYS | CB1.39 (VSYS) |
| 4 | ~{EN} | CB1.37 (3.3V_EN) |
| 11 | ~{RESET} | CB1.30 (/RUN), SW1.2 (S) |
