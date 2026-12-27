# Adafruit Ultimate GPS Featherwing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather GPS serial

SJ2 and SJ3 cross the receiver and Feather serial lines. SJ1 links reset.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | FB1.1 (P$1), JP4.9 |
| 16 | G | — |
| 4 | GND | B1.-, C1.2, C2.2, JP4.7, R1.1, R2.1, SW1.A (P), SW1.A' (P1), U1.P$12 (GND), U1.P$19 (GND), U1.P$3 (GND), U1.P$8 (GND) and 2 more in the pin evidence |
| 19 | H | — |
| 20 | I | — |
| 21 | J | — |
| 22 | K | — |
| 13 | MISO | — |
| 12 | MOSI | — |
| 3 | AREF | JP4.8 |
| 27 | EN | JP2.1 |
| 23 | L | JP2.5 |
| 24 | M | JP2.4 |
| 25 | N | JP2.3 |
| 5 | A | JP4.6 |
| 6 | B | JP4.5 |
| 7 | C | JP4.4 |
| 8 | D | JP4.3 |
| 9 | E | JP4.2 |
| 10 | F | JP4.1 |
| 14 | RX | SJ2.2 |
| 15 | TX | SJ3.2 |
| 26 | USB | JP2.2 |
| 1 | RST | JP4.10, SJ1.1, SW1.B (S), SW1.B' (S1) |
| 11 | SCK | — |
| 18 | SCL | — |
| 17 | SDA | — |
| 28 | — | — |

## JP4 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3V | FB1.1 (P$1), MS1.2 (3V) |
| 7 | GND | B1.-, C1.2, C2.2, MS1.4 (GND), R1.1, R2.1, SW1.A (P), SW1.A' (P1), U1.P$12 (GND), U1.P$19 (GND), U1.P$3 (GND), U1.P$8 (GND) and 2 more in the pin evidence |
| 8 | AREF | MS1.3 (AREF) |
| 6 | A | MS1.5 (GPIOA0) |
| 5 | B | MS1.6 (GPIOA1) |
| 4 | C | MS1.7 (GPIOA2) |
| 3 | D | MS1.8 (GPIOA3) |
| 2 | E | MS1.9 (GPIOA4) |
| 1 | F | MS1.10 (GPIOA5) |
| 10 | RST | MS1.1 (~{RESET}), SJ1.1, SW1.B (S), SW1.B' (S1) |

## JP3 · Serial access

Receiver TX and RX reach SJ2 and SJ3.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPS_RX | SJ3.1, U1.P$10 (RX) |
| 2 | GPS_TX | SJ2.1, U1.P$9 (TX) |

## JP1 · GPS status

1PPS, FIX, ENABLE and receiver reset reach the control branches.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 1PPS | U1.P$13 (1PPS) |
| 4 | ENABLE | Q1.1 (G), R2.2 |
| 2 | FIX | LED1.A, U1.P$5 (3D-FIX) |
| 1 | GPS_RESET | SJ1.2, U1.P$2 (NRESET) |

## JP2 · Host breakout

MS1 GPIO11–13 share the row with USB and enable.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | MS1.27 (EN) |
| 5 | L | MS1.23 (GPIO11) |
| 4 | M | MS1.24 (GPIO12) |
| 3 | N | MS1.25 (GPIO13) |
| 2 | USB | MS1.26 (USB) |
