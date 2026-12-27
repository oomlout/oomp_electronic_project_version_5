# Adafruit Dragon Tail · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, P0, P1, P2, P3, P4, P5 and more · connects to MB1 MICRO:BIT_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | JP2.2, JP4.2, MB1.35 (GND), MB1.36 (GND), MB1.37 (GND), MB1.38 (GND), MB1.39 (GND), MB1.40 (GND) |
| 2 | P0 | MB1.2 (P0), MB1.3 (P0), MB1.4 (P0), MB1.5 (P0) |
| 3 | P1 | MB1.10 (P1), MB1.11 (P1), MB1.12 (P1), MB1.13 (P1) |
| 4 | P2 | MB1.19 (P2), MB1.20 (P2), MB1.21 (P2), MB1.22 (P2) |
| 5 | P3 | MB1.1 (P3/LEDCOL1) |
| 6 | P4 | MB1.6 (P4/LEDCOL2) |
| 7 | P5 | MB1.7 (P5/BUTTON_A) |
| 8 | P6 | MB1.8 (P6/LEDCOL9) |
| 9 | P7 | MB1.9 (P7/LEDCOL8) |
| 10 | P8 | MB1.14 (P8) |
| 11 | P9 | MB1.15 (P9/LEDCOL7) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, P10, P11, P12, P13, P14 and more · connects to MB1 MICRO:BIT_RA

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP4.1, MB1.27 (+3.3V), MB1.28 (+3.3V), MB1.29 (+3.3V), MB1.30 (+3.3V), MB1.31 (+3.3V), MB1.32 (+3.3V) |
| 2 | GND | JP1.1, JP4.2, MB1.35 (GND), MB1.36 (GND), MB1.37 (GND), MB1.38 (GND), MB1.39 (GND), MB1.40 (GND) |
| 11 | P10 | MB1.16 (P10/LEDCOL3) |
| 10 | P11 | MB1.17 (P11/BUTTON_B) |
| 9 | P12 | MB1.18 (P12) |
| 8 | P13 | MB1.23 (P13/SCK) |
| 7 | P14 | MB1.24 (P14/MISO) |
| 6 | P15 | MB1.25 (P15/MOSI) |
| 5 | P16 | MB1.26 (P16) |
| 4 | SCL | MB1.33 (P19/SCL) |
| 3 | SDA | MB1.34 (P20/SDA) |

## JP4 · Power rails

Exposes 3.3V, GND

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP2.1, MB1.27 (+3.3V), MB1.28 (+3.3V), MB1.29 (+3.3V), MB1.30 (+3.3V), MB1.31 (+3.3V), MB1.32 (+3.3V) |
| 2 | GND | JP1.1, JP2.2, MB1.35 (GND), MB1.36 (GND), MB1.37 (GND), MB1.38 (GND), MB1.39 (GND), MB1.40 (GND) |
