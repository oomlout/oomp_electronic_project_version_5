# My Daq Breadboard · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · DAQ analog and digital I/O

AI0 and AI1 differential pairs, AO0 and AO1, and DIO0 through DIO7 expose the measurement channels.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 20 | +15V | JP2.1 (+15V), JP3.20 |
| 19 | -15V | JP2.2 (-15V), JP3.19 |
| 1 | 5V | JP2.20 (5V), JP3.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17, JP6.18 and 50 more in the pin evidence |
| 18 | AGND_15V | JP2.3 (AGND_15V), JP3.18 |
| 15 | AGND_IO | JP2.6 (AGND_IO), JP3.15 |
| 14 | AI0+ | JP2.7 (AI0+), JP3.14 |
| 13 | AI0- | JP2.8 (AI0-), JP3.13 |
| 12 | AI1+ | JP2.9 (AI1+), JP3.12 |
| 11 | AI1- | JP2.10 (AN1-), JP3.11 |
| 17 | AO0 | JP2.4 (AO0), JP3.17 |
| 16 | AO1 | JP2.5 (AO1), JP3.16 |
| 10 | DIO0 | JP2.11 (DIO0), JP3.10 |
| 9 | DIO1 | JP2.12 (DIO1), JP3.9 |
| 8 | DIO2 | JP2.13 (DIO2), JP3.8 |
| 7 | DIO3 | JP2.14 (DIO3), JP3.7 |
| 6 | DIO4 | JP2.15 (DIO4), JP3.6 |
| 5 | DIO5 | JP2.16 (DIO5), JP3.5 |
| 4 | DIO6 | JP2.17 (DIO6), JP3.4 |
| 3 | DIO7 | JP2.18 (DIO7), JP3.3 |
| 2 | GND | JP2.19 (DGND), JP3.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17, JP5.18 and 50 more in the pin evidence |

## JP3 · DAQ analog and digital I/O

AI0 and AI1 differential pairs, AO0 and AO1, and DIO0 through DIO7 expose the measurement channels.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 20 | +15V | JP2.1 (+15V), JP4.20 |
| 19 | -15V | JP2.2 (-15V), JP4.19 |
| 1 | 5V | JP2.20 (5V), JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17, JP6.18 and 50 more in the pin evidence |
| 18 | AGND_15V | JP2.3 (AGND_15V), JP4.18 |
| 15 | AGND_IO | JP2.6 (AGND_IO), JP4.15 |
| 14 | AI0+ | JP2.7 (AI0+), JP4.14 |
| 13 | AI0- | JP2.8 (AI0-), JP4.13 |
| 12 | AI1+ | JP2.9 (AI1+), JP4.12 |
| 11 | AI1- | JP2.10 (AN1-), JP4.11 |
| 17 | AO0 | JP2.4 (AO0), JP4.17 |
| 16 | AO1 | JP2.5 (AO1), JP4.16 |
| 10 | DIO0 | JP2.11 (DIO0), JP4.10 |
| 9 | DIO1 | JP2.12 (DIO1), JP4.9 |
| 8 | DIO2 | JP2.13 (DIO2), JP4.8 |
| 7 | DIO3 | JP2.14 (DIO3), JP4.7 |
| 6 | DIO4 | JP2.15 (DIO4), JP4.6 |
| 5 | DIO5 | JP2.16 (DIO5), JP4.5 |
| 4 | DIO6 | JP2.17 (DIO6), JP4.4 |
| 3 | DIO7 | JP2.18 (DIO7), JP4.3 |
| 2 | GND | JP2.19 (DGND), JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17, JP5.18 and 50 more in the pin evidence |

## JP5 · Ground access

Connect the common return · Exposes GND

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 10 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 11 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 12 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 13 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 14 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 15 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 16 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 17 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 18 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 19 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 2 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 20 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 21 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 22 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 23 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 24 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 25 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 26 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 27 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 28 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 29 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 3 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 30 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 4 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 5 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 6 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 7 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 8 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |
| 9 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP7.1, JP7.10, JP7.11, JP7.12, JP7.13, JP7.14, JP7.15, JP7.16, JP7.17 and 21 more in the pin evidence |

## JP6 · Power rails

Exposes 5V

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 10 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 11 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 12 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 13 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 14 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 15 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 16 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 17 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 18 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 19 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 2 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 20 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 21 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 22 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 23 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 24 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 25 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 26 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 27 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 28 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 29 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 3 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 30 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 4 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 5 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 6 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 7 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 8 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |
| 9 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP8.1, JP8.10, JP8.11, JP8.12, JP8.13, JP8.14, JP8.15, JP8.16, JP8.17 and 21 more in the pin evidence |

## JP7 · Ground access

Connect the common return · Exposes GND

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 10 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 11 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 12 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 13 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 14 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 15 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 16 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 17 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 18 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 19 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 2 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 20 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 21 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 22 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 23 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 24 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 25 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 26 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 27 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 28 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 29 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 3 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 30 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 4 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 5 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 6 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 7 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 8 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |
| 9 | GND | JP2.19 (DGND), JP3.2, JP4.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.17 and 21 more in the pin evidence |

## JP8 · Power rails

Exposes 5V

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 10 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 11 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 12 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 13 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 14 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 15 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 16 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 17 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 18 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 19 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 2 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 20 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 21 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 22 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 23 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 24 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 25 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 26 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 27 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 28 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 29 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 3 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 30 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 4 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 5 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 6 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 7 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 8 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
| 9 | 5V | JP2.20 (5V), JP3.1, JP4.1, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16, JP6.17 and 21 more in the pin evidence |
