# Adafruit Neo PXL8 M0 Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather M0 pixel control

Check the five TCC links for signal selection before driving the parallel pixel channels.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, IC3.3 (~{SHDN}), IC3.5 (VIN), JP3.1 |
| 5 | A0 | JP12.9 |
| 6 | A1 | JP12.8 |
| 7 | A2 | JP12.7 |
| 8 | A3 | IC2.2 (I), JP12.6 |
| 9 | A4 | IC2.5 (I), JP12.5 |
| 10 | A5 | JP12.4 |
| 3 | AREF | JP5.1 |
| 19 | D5 | JP8.1, SJ4.1 |
| 20 | D6 | JP9.9 |
| 21 | D9 | JP9.8 |
| 22 | D10 | JP9.7, SJ1.3 |
| 23 | D11 | JP9.6, SJ5.3 |
| 24 | D12 | JP9.5, SJ2.3 |
| 25 | D13 | IC1.2 (I), JP9.4 |
| 27 | EN | JP9.2 |
| 16 | G | JP1.1 |
| 4 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 18 more in the pin evidence |
| 13 | MISO | JP12.1, SJ5.1 |
| 12 | MOSI | JP12.2, SJ3.3 |
| 1 | RESET | JP2.1 |
| 14 | RX | JP11.1, SJ2.1 |
| 11 | SCK | JP12.3, SJ4.3 |
| 18 | SCL | JP7.1 |
| 17 | SDA | JP6.1, SJ3.1 |
| 15 | TX | JP10.1, SJ1.1 |
| 26 | USB | JP9.3 |
| 28 | VBAT | JP9.1 |

## JP12 · Host SPI and GPIO

MOSI, MISO, SCK and A0–5 run to the Feather row.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | A0 | MS1.5 (GPIOA0) |
| 8 | A1 | MS1.6 (GPIOA1) |
| 7 | A2 | MS1.7 (GPIOA2) |
| 6 | A3 | IC2.2 (I), MS1.8 (GPIOA3) |
| 5 | A4 | IC2.5 (I), MS1.9 (GPIOA4) |
| 4 | A5 | MS1.10 (GPIOA5) |
| 10 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 18 more in the pin evidence |
| 1 | MISO | MS1.13 (GPIOMISO), SJ5.1 |
| 2 | MOSI | MS1.12 (GPIOMOSI), SJ3.3 |
| 3 | SCK | MS1.11 (GPIOSCK), SJ4.3 |

## JP1 · Host G

G contact reaches MS1. Check the per-pin map for selection links.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | G | MS1.16 (NC) |

## JP10 · Host TX

TX contact reaches MS1. Check the per-pin map for selection links.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | TX | MS1.15 (GPIOTX), SJ1.1 |

## JP11 · Host RX

RX contact reaches MS1. Check the per-pin map for selection links.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RX | MS1.14 (GPIORX), SJ2.1 |

## JP2 · Host RESET

RESET contact reaches MS1. Check the per-pin map for selection links.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RESET | MS1.1 (~{RESET}) |

## JP3 · Power rails

Shared contacts on 3.3V.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, IC3.3 (~{SHDN}), IC3.5 (VIN), MS1.2 (3V) |

## JP5 · Host AREF

AREF contact reaches MS1. Check the per-pin map for selection links.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AREF | MS1.3 (AREF) |

## JP6 · Host SDA

SDA contact reaches MS1. Check the per-pin map for selection links.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SDA | MS1.17 (GPIOSDA), SJ3.1 |

## JP7 · Host SCL

SCL contact reaches MS1. Check the per-pin map for selection links.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCL | MS1.18 (GPIOSCL) |

## JP8 · Host D5

D5 contact reaches MS1. Check the per-pin map for selection links.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D5 | MS1.19 (GPIO5), SJ4.1 |

## JP9 · Host I/O and power

D6 and D9–13 share EN, USB and VBAT on MS1.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | D6 | MS1.20 (GPIO6) |
| 8 | D9 | MS1.21 (GPIO9) |
| 7 | D10 | MS1.22 (GPIO10), SJ1.3 |
| 6 | D11 | MS1.23 (GPIO11), SJ5.3 |
| 5 | D12 | MS1.24 (GPIO12), SJ2.3 |
| 4 | D13 | IC1.2 (I), MS1.25 (GPIO13) |
| 2 | EN | MS1.27 (EN) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## NEO_OUT0 · Pixel outputs

NEO0–7 fan out from R2 and R1 to CN2 and CN1.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 11 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 13 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 15 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 3 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 5 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 7 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 9 | GND | C1.2, C2.2, CN1.1, CN1.3, CN1.5, CN1.7, CN2.1, CN2.3, CN2.5, CN2.7, IC1.1 (OE), IC1.10 (OE) and 11 more in the pin evidence |
| 16 | NEO0 | CN2.8, R2.5 (2) |
| 14 | NEO1 | CN2.6, R2.6 (2) |
| 12 | NEO2 | CN2.4, R2.7 (2) |
| 10 | NEO3 | CN2.2, R2.8 (2) |
| 8 | NEO4 | CN1.8, R1.5 (2) |
| 6 | NEO5 | CN1.6, R1.6 (2) |
| 4 | NEO6 | CN1.4, R1.7 (2) |
| 2 | NEO7 | CN1.2, R1.8 (2) |
