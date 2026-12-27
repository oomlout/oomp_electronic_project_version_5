# Adafruit Neo Key Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 10 | H | MS1.19 (GPIO5), SJ1.1 |
| 9 | I | MS1.20 (GPIO6), SJ2.1 |
| 8 | J | MS1.21 (GPIO9), SJ3.1 |
| 7 | K | MS1.22 (GPIO10) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | CONN1.4 (SCL), MS1.18 (GPIOSCL) |
| 12 | SDA | CONN1.3 (SDA), MS1.17 (GPIOSDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## MS1 · Feather keys and pixels

SJ1 and SJ2 select the keys. SJ3 can route J to the input of LED2.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, CONN1.2 (V+), JP6.15, LED1.1-VDD (VDD), LED2.1-VDD (VDD), R1.2, R2.2 |
| 5 | A | JP6.12 |
| 3 | AREF | JP6.14 |
| 6 | B | JP6.11 |
| 7 | C | JP6.10 |
| 8 | D | JP6.9 |
| 9 | E | JP6.8 |
| 27 | EN | JP5.2 |
| 10 | F | JP6.7 |
| 16 | G | JP6.1 |
| 4 | GND | C1.2, C2.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP6.13, LED1.3-GND (GND), LED2.3-GND (GND), SW1.1 (P$1), SW2.1 (P$1), SW3.2 (S) |
| 19 | H | JP5.10, SJ1.1 |
| 20 | I | JP5.9, SJ2.1 |
| 21 | J | JP5.8, SJ3.1 |
| 22 | K | JP5.7 |
| 23 | L | JP5.6 |
| 24 | M | JP5.5 |
| 13 | MISO | JP6.4 |
| 12 | MOSI | JP6.5 |
| 25 | N | JP5.4 |
| 14 | RX | JP6.3 |
| 11 | SCK | JP6.6 |
| 18 | SCL | CONN1.4 (SCL), JP5.11 |
| 17 | SDA | CONN1.3 (SDA), JP5.12 |
| 15 | TX | JP6.2 |
| 26 | USB | JP5.3 |
| 28 | VBAT | JP5.1 |
| 1 | ~{RESET} | JP6.16, SW3.1 (P) |

## JP6 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, CONN1.2 (V+), LED1.1-VDD (VDD), LED2.1-VDD (VDD), MS1.2 (3V), R1.2, R2.2 |
| 12 | A | MS1.5 (GPIOA0) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C2.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), LED1.3-GND (GND), LED2.3-GND (GND), MS1.4 (GND), SW1.1 (P$1), SW2.1 (P$1), SW3.2 (S) |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX) |
| 16 | ~{RESET} | MS1.1 (~{RESET}), SW3.1 (P) |

## JP1 · Keys and pixels

SWITCHA and SWITCHB reach SW1 and SW2. NEO_IN feeds LED2 and NEO_OUT leaves LED1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | NEO_IN | LED2.4-DIN (DI), SJ3.2 |
| 4 | NEO_OUT | LED1.2-DOUT (DO) |
| 1 | SWITCHA | R1.1, SJ1.2, SW1.2 (P$2) |
| 2 | SWITCHB | R2.1, SJ2.2, SW2.2 (P$2) |
