# Adafruit Pi Cowbell DVI Output for Pico · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes CKN, CKP, D0N, D0P, D1N, D1P, D2N and more · connects to CB1 PICOWBELL_THM / CONN1 STEMMA_I2C_QT

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | CKN | CB1.17 (GPIO13), R15.8 (2) |
| 16 | CKP | CB1.16 (GPIO12), R15.7 (2) |
| 15 | D0N | CB1.15 (GPIO11), R15.6 (2) |
| 14 | D0P | CB1.14 (GPIO10), R15.5 (2) |
| 12 | D1N | CB1.12 (GPIO9), R14.8 (2) |
| 11 | D1P | CB1.11 (GPIO8), R14.7 (2) |
| 10 | D2N | CB1.10 (GPIO7), R14.6 (2) |
| 9 | D2P | CB1.9 (GPIO6), R14.5 (2) |
| 13 | GND | C11.1, C14.2, C19.2, C21.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND) and 18 more in the pin evidence |
| 3 | GND | C11.1, C14.2, C19.2, C21.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND) and 18 more in the pin evidence |
| 8 | GND | C11.1, C14.2, C19.2, C21.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND) and 18 more in the pin evidence |
| 1 | IO0 | CB1.1 (GPIO0) |
| 2 | IO1 | CB1.2 (GPIO1) |
| 4 | IO2 | CB1.4 (GPIO2) |
| 5 | IO3 | CB1.5 (GPIO3), SJ1.2 |
| 7 | SCL | CB1.7 (GPIO5), CONN1.4 (SCL), Q2.1 (S), R1.4 (1) |
| 6 | SDA | CB1.6 (GPIO4), CONN1.3 (SDA), Q2.4 (S), R1.3 (1) |

## JP3 · SPI access

Access the synchronous serial bus · Exposes 3.3V, AD0, AD1, AD2, GND, IO20, IO21 and more · connects to CB1 PICOWBELL_THM / SW1 RKB2

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C11.2, C14.1, CB1.36 (3.3V), CONN1.2 (V+), Q2.2 (G), Q2.5 (G), R1.5 (2), R1.6 (2) |
| 10 | AD0 | CB1.31 (GPIO26/AD0) |
| 9 | AD1 | CB1.32 (GPIO27/AD1) |
| 7 | AD2 | CB1.34 (GPIO28/AD2) |
| 13 | GND | C11.1, C14.2, C19.2, C21.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND) and 18 more in the pin evidence |
| 3 | GND | C11.1, C14.2, C19.2, C21.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND) and 18 more in the pin evidence |
| 8 | GND | C11.1, C14.2, C19.2, C21.2, CB1.13 (GND), CB1.18 (GND), CB1.23 (GND), CB1.28 (GND), CB1.3 (GND), CB1.33 (GND), CB1.38 (GND), CB1.8 (GND) and 18 more in the pin evidence |
| 15 | IO20 | CB1.26 (GPIO20) |
| 14 | IO21 | CB1.27 (GPIO21) |
| 12 | IO22 | CB1.29 (GPIO22) |
| 16 | MOSI | CB1.25 (GPIO19) |
| 17 | SCK | CB1.24 (GPIO18) |
| 1 | VBUS | CB1.40 (VBUS) |
| 6 | VREF | CB1.35 (ADC_VREF) |
| 2 | VSYS | C19.1, C21.1, CB1.39 (VSYS), R1.1, R1.2 (1), X2.18 (+5V) |
| 4 | !EN | CB1.37 (3.3V_EN) |
| 11 | !RESET | CB1.30 (/RUN), SW1.B (S), SW1.B' (S1) |

## JP1 · Display sideband signals

CEC, HPD_3V and UTIL expose display control and hot-plug signals.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CEC | X2.14 (CEC) |
| 1 | HPD_3V | R16.1, R17.1 |
| 2 | UTIL | X2.17 (UTILITY) |
