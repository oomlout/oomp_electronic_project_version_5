# Adafruit Pi Cowbell Adalogger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes GND, IO0, IO1, IO2, IO3, IO6, IO7 and more · connects to CB1 PICOWBELL_THM / CONN1 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | B1.-, C1.2, C2.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND) and 14 more in the pin evidence |
| 3 | GND | B1.-, C1.2, C2.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND) and 14 more in the pin evidence |
| 8 | GND | B1.-, C1.2, C2.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND) and 14 more in the pin evidence |
| 15 | IO0 | CB1.1 (GPIO0) |
| 14 | IO1 | CB1.2 (GPIO1) |
| 12 | IO2 | CB1.4 (GPIO2) |
| 11 | IO3 | CB1.5 (GPIO3) |
| 7 | IO6 | CB1.9 (GPIO6) |
| 6 | IO7 | CB1.10 (GPIO7) |
| 5 | IO8 | CB1.11 (GPIO8) |
| 4 | IO9 | CB1.12 (GPIO9) |
| 2 | IO10 | CB1.14 (GPIO10) |
| 1 | IO11 | CB1.15 (GPIO11) |
| 9 | SCL | CB1.7 (GPIO5), CONN1.4 (SCL), IC1.6 (SCL), R2.2 |
| 10 | SDA | CB1.6 (GPIO4), CONN1.3 (SDA), IC1.5 (SDA), R1.1 |

## JP4 · Analog signals + Digital I/O

Exposes 3.3V, AD0, AD1, AD2, GND, IO20, IO21 and more · connects to CB1 PICOWBELL_THM / SW2 tact

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C2.1, CB1.36 (3.3V), CONN1.2 (V+), R1.2, R2.1, R3.1, R4.1, X1.4 (SD_VDD) |
| 10 | AD0 | CB1.31 (GPIO26/AD0) |
| 9 | AD1 | CB1.32 (GPIO27/AD1) |
| 7 | AD2 | CB1.34 (GPIO28/AD2) |
| 13 | GND | B1.-, C1.2, C2.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND) and 14 more in the pin evidence |
| 3 | GND | B1.-, C1.2, C2.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND) and 14 more in the pin evidence |
| 8 | GND | B1.-, C1.2, C2.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND), CONN1.1 (GND) and 14 more in the pin evidence |
| 15 | IO20 | CB1.26 (GPIO20) |
| 14 | IO21 | CB1.27 (GPIO21) |
| 12 | IO22 | CB1.29 (GPIO22) |
| 1 | VBUS | CB1.40 (VBUS) |
| 6 | VREF | CB1.35 (ADC_VREF) |
| 2 | VSYS | CB1.39 (VSYS) |
| 4 | ~{EN} | CB1.37 (3.3V_EN) |
| 11 | ~{RESET} | CB1.30 (/RUN), SW2.A (P), SW2.A' (P1) |
