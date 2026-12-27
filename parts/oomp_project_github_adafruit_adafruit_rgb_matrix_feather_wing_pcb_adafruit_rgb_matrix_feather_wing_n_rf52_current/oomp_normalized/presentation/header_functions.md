# Adafruit RGB Matrix Feather Wing n RF52 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Matrix host row

ADDR_A to D, R1, B2 and CLK share MS1. SCL and SDA pass through.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | ADDR_A | JP2.4, JP15.9, MS1.22 (GPIO10) |
| 10 | ADDR_B | JP3.5, JP15.10, MS1.19 (GPIO5) |
| 4 | ADDR_C | JP2.3, JP15.11, MS1.25 (GPIO13) |
| 8 | ADDR_D | JP3.6, JP15.12, MS1.21 (GPIO9) |
| 6 | B2 | JP2.5, JP15.7, MS1.23 (GPIO11) |
| 5 | CLK | JP2.2, JP15.13, MS1.24 (GPIO12) |
| 2 | EN | IC2.3 (EN), MS1.27 (EN), R1.1 |
| 9 | R1 | JP2.8, JP15.1, MS1.20 (GPIO6) |
| 11 | SCL | MS1.18 (GPIOSCL) |
| 12 | SDA | MS1.17 (GPIOSDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP4 · Matrix host row

R2, B1, G2 and G1 plus LAT and OE reach JP15. SPI passes through.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C7.1, IC2.5 (VOUT), MS1.2 (3V) |
| 10 | A2 | MS1.7 (GPIOA2) |
| 9 | A3 | MS1.8 (GPIOA3) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B1 | JP2.7, JP15.3, MS1.6 (GPIOA1) |
| 1 | G | MS1.16 (NC) |
| 7 | G1 | JP3.1, JP15.2, MS1.10 (GPIOA5) |
| 8 | G2 | JP3.3, JP15.6, MS1.9 (GPIOA4) |
| 13 | GND | C6.2, C7.2, IC2.2 (GND), JP3.2, JP15.4, MS1.4 (GND), Q2.4 (G), SW1.A (P), SW1.A' (P1), X1.GND, X1.GNDBREAK, X2.P$3 (1) |
| 3 | LAT | JP3.7, JP15.14, MS1.14 (GPIORX) |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 2 | OE | JP2.1, JP15.15, MS1.15 (GPIOTX) |
| 12 | R2 | JP2.6, JP15.5, MS1.5 (GPIOA0) |
| 16 | RESET | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
| 6 | SCK | MS1.11 (GPIOSCK) |

## JP2 · Matrix row 1

OE, CLK, A and C addresses and red and blue data share JP15.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | ADDR_A | JP1.7, JP15.9, MS1.22 (GPIO10) |
| 3 | ADDR_C | JP1.4, JP15.11, MS1.25 (GPIO13) |
| 7 | B1 | JP4.11, JP15.3, MS1.6 (GPIOA1) |
| 5 | B2 | JP1.6, JP15.7, MS1.23 (GPIO11) |
| 2 | CLK | JP1.5, JP15.13, MS1.24 (GPIO12) |
| 1 | OE | JP4.2, JP15.15, MS1.15 (GPIOTX) |
| 8 | R1 | JP1.9, JP15.1, MS1.20 (GPIO6) |
| 6 | R2 | JP4.12, JP15.5, MS1.5 (GPIOA0) |

## JP3 · Matrix row 2

Green data, LAT, B and D addresses, ground and separate E contacts share JP15.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADDR_B | JP1.10, JP15.10, MS1.19 (GPIO5) |
| 6 | ADDR_D | JP1.8, JP15.12, MS1.21 (GPIO9) |
| 4 | E' | JP15.8 |
| 8 | E'' | JP15.16 |
| 1 | G1 | JP4.7, JP15.2, MS1.10 (GPIOA5) |
| 3 | G2 | JP4.8, JP15.6, MS1.9 (GPIOA4) |
| 2 | GND | C6.2, C7.2, IC2.2 (GND), JP4.13, JP15.4, MS1.4 (GND), Q2.4 (G), SW1.A (P), SW1.A' (P1), X1.GND, X1.GNDBREAK, X2.P$3 (1) |
| 7 | LAT | JP4.3, JP15.14, MS1.14 (GPIORX) |

## JP15 · Matrix output

JP2 and JP3 repeat RGB data, CLK, OE, LAT, addresses and separate E contacts.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADDR_A | JP1.7, JP2.4, MS1.22 (GPIO10) |
| 10 | ADDR_B | JP1.10, JP3.5, MS1.19 (GPIO5) |
| 11 | ADDR_C | JP1.4, JP2.3, MS1.25 (GPIO13) |
| 12 | ADDR_D | JP1.8, JP3.6, MS1.21 (GPIO9) |
| 3 | B1 | JP2.7, JP4.11, MS1.6 (GPIOA1) |
| 7 | B2 | JP1.6, JP2.5, MS1.23 (GPIO11) |
| 13 | CLK | JP1.5, JP2.2, MS1.24 (GPIO12) |
| 8 | E' | JP3.4 |
| 16 | E'' | JP3.8 |
| 2 | G1 | JP3.1, JP4.7, MS1.10 (GPIOA5) |
| 6 | G2 | JP3.3, JP4.8, MS1.9 (GPIOA4) |
| 4 | GND | C6.2, C7.2, IC2.2 (GND), JP3.2, JP4.13, MS1.4 (GND), Q2.4 (G), SW1.A (P), SW1.A' (P1), X1.GND, X1.GNDBREAK, X2.P$3 (1) |
| 14 | LAT | JP3.7, JP4.3, MS1.14 (GPIORX) |
| 15 | OE | JP2.1, JP4.2, MS1.15 (GPIOTX) |
| 1 | R1 | JP1.9, JP2.8, MS1.20 (GPIO6) |
| 5 | R2 | JP2.6, JP4.12, MS1.5 (GPIOA0) |

## MS1 · Feather host

RGB and address lines run to JP15. RX and TX carry LAT and OE. SPI and I²C pass through.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C7.1, IC2.5 (VOUT), JP4.15 |
| 7 | A2 | JP4.10 |
| 8 | A3 | JP4.9 |
| 22 | ADDR_A | JP1.7, JP2.4, JP15.9 |
| 19 | ADDR_B | JP1.10, JP3.5, JP15.10 |
| 25 | ADDR_C | JP1.4, JP2.3, JP15.11 |
| 21 | ADDR_D | JP1.8, JP3.6, JP15.12 |
| 3 | AREF | JP4.14 |
| 6 | B1 | JP2.7, JP4.11, JP15.3 |
| 23 | B2 | JP1.6, JP2.5, JP15.7 |
| 24 | CLK | JP1.5, JP2.2, JP15.13 |
| 27 | EN | IC2.3 (EN), JP1.2, R1.1 |
| 16 | G | JP4.1 |
| 10 | G1 | JP3.1, JP4.7, JP15.2 |
| 9 | G2 | JP3.3, JP4.8, JP15.6 |
| 4 | GND | C6.2, C7.2, IC2.2 (GND), JP3.2, JP4.13, JP15.4, Q2.4 (G), SW1.A (P), SW1.A' (P1), X1.GND, X1.GNDBREAK, X2.P$3 (1) |
| 14 | LAT | JP3.7, JP4.3, JP15.14 |
| 13 | MISO | JP4.4 |
| 12 | MOSI | JP4.5 |
| 15 | OE | JP2.1, JP4.2, JP15.15 |
| 20 | R1 | JP1.9, JP2.8, JP15.1 |
| 5 | R2 | JP2.6, JP4.12, JP15.5 |
| 1 | RESET | JP4.16, SW1.B (S), SW1.B' (S1) |
| 11 | SCK | JP4.6 |
| 18 | SCL | JP1.11 |
| 17 | SDA | JP1.12 |
| 26 | USB | JP1.3 |
| 28 | VBAT | JP1.1 |
