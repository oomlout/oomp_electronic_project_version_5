# Adafruit Dot Star Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather pixels

GPIO13 and GPIO11 reach CIN and DIN via SJ1 and SJ2. Check links before driving JP3 and JP4.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | — |
| 5 | A0 | TP8.P$1 |
| 6 | A1 | TP11.P$1 |
| 7 | A2 | TP10.P$1 |
| 9 | A4 | TP9.P$1 |
| 10 | A5 | TP7.P$1 |
| 27 | ENABLE | Q1.1 (G) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, LED1.4 (GND), LED2.4 (GND), LED3.4 (GND), LED4.4 (GND) and 71 more in the pin evidence |
| 19 | H | TP1.P$1 |
| 20 | I | TP3.P$1 |
| 21 | J | TP2.P$1 |
| 22 | K | TP4.P$1 |
| 23 | L | SJ2.1 |
| 12 | MOSI | TP6.P$1 |
| 25 | N | SJ1.1 |
| 1 | RESET | SW1.A (P), SW1.A' (P1) |
| 11 | SCK | TP5.P$1 |
| 28 | VBAT | D2.A |
| 26 | VBUS | D1.A |
| 3 | AREF | — |
| 24 | M | — |
| 8 | A3 | — |
| 13 | MISO | — |
| 14 | RX | — |
| 18 | SCL | — |
| 17 | SDA | — |
| 15 | TX | — |
| 16 | G | — |

## JP3 · Pixel input

DIN feeds LED1. SJ2 can connect MS1 GPIO11.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIN | LED1.6 (DI), SJ2.2 |

## JP4 · Pixel clock

CIN feeds LED1. SJ1 can connect MS1 GPIO13.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CIN | LED1.5 (CKI), SJ1.2 |
