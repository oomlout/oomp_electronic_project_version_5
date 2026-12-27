# Adafruit RGB Matrix Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · Clock and latch

D8 to D10 can feed CLK, OE and LAT. SCL and SDA pass to the host.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | U$41.AREF |
| 10 | D8 | SJ8.1, U$41.D8 |
| 9 | D9 | SJ9.1, U$41.D9 |
| 8 | D10 | SJ14.2, U$41.D10 |
| 7 | D11 | U$41.D11 |
| 6 | D12 | U$41.D12 |
| 5 | D13 | U$41.D13 |
| 4 | GND | JP3.2, JP4.2, JP4.3, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND), U$41.GND@3 (GND) |
| 1 | SCL | U$41.SCL |
| 2 | SDA | U$41.SDA |

## JP2 · Matrix row 1

OE, CLK, A and C addresses and red and blue data share JP15.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | ADDR_A | JP15.9, SJ6.2 |
| 3 | ADDR_C | JP15.11, SJ7.2 |
| 7 | B1 | JP15.3, SJ3.2 |
| 5 | B2 | JP15.7, SJ5.2 |
| 2 | CLK | JP15.13, SJ8.2 |
| 1 | OE | JP15.15, SJ9.2 |
| 8 | R1 | JP15.1, SJ2.2 |
| 6 | R2 | JP15.5, SJ4.2 |

## JP3 · Matrix row 2

Green data, LAT, B and D addresses, ground and separate E contacts share JP15.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADDR_B | JP15.10, SJ12.1 |
| 6 | ADDR_D | JP15.12, SJ13.1 |
| 4 | E_1 | JP15.8 |
| 8 | E_2 | JP15.16 |
| 1 | G1 | JP15.2, SJ10.1 |
| 3 | G2 | JP15.6, SJ1.1 |
| 2 | GND | JP4.2, JP4.3, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND), U$41.GND@3 (GND) |
| 7 | LAT | JP15.14, SJ14.1 |

## JP8 · Row address

A0 to A3 can reach ADDR_A through D via jumpers. A4 and A5 pass to U$41.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | SJ6.1, U$41.A0 |
| 5 | A1 | SJ12.2, U$41.A1 |
| 4 | A2 | SJ7.1, U$41.A2 |
| 3 | A3 | SJ13.2, U$41.A3 |
| 2 | A4 | U$41.A4 (A4/SDA) |
| 1 | A5 | U$41.A5 (A5/SCL) |

## JP1 · Pixel data

D2 to D7 can route to both RGB groups through jumpers.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | U$41.D0 |
| 7 | D1 | U$41.D1 |
| 6 | D2 | SJ2.1, U$41.D2 |
| 5 | D3 | SJ10.2, U$41.D3 |
| 4 | D4 | SJ3.1, U$41.D4 |
| 3 | D5 | SJ4.1, U$41.D5 |
| 2 | D6 | SJ1.2, U$41.D6 |
| 1 | D7 | SJ5.1, U$41.D7 |

## JP4 · Shield power

Reset reaches S4 and +5V reaches MATRIX_PWR0. Pin 8 shares RESERVED.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V | U$41.3V |
| 4 | +5V | MATRIX_PWR0.P$4 (P2), U$41.5V, U$41.5V_ICSP (5V) |
| 2 | GND | JP3.2, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND), U$41.GND@3 (GND) |
| 3 | GND | JP3.2, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND), U$41.GND@3 (GND) |
| 7 | IOREF | U$41.IOREF |
| 8 | NC | U$41.RESERVED |
| 1 | VIN | U$41.VIN |
| 6 | !RESET | S4.1 (S), S4.2 (S1), U$41.RESET (/RESET), U$41.RESET_ICSP (RST) |

## JP15 · Matrix output

JP2 and JP3 repeat RGB data, CLK, OE, LAT, addresses and separate E contacts.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADDR_A | JP2.4, SJ6.2 |
| 10 | ADDR_B | JP3.5, SJ12.1 |
| 11 | ADDR_C | JP2.3, SJ7.2 |
| 12 | ADDR_D | JP3.6, SJ13.1 |
| 3 | B1 | JP2.7, SJ3.2 |
| 7 | B2 | JP2.5, SJ5.2 |
| 13 | CLK | JP2.2, SJ8.2 |
| 8 | E_1 | JP3.4 |
| 16 | E_2 | JP3.8 |
| 2 | G1 | JP3.1, SJ10.1 |
| 6 | G2 | JP3.3, SJ1.1 |
| 4 | GND | JP3.2, JP4.2, JP4.3, JP6.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND), U$41.GND@3 (GND) |
| 14 | LAT | JP3.7, SJ14.1 |
| 15 | OE | JP2.1, SJ9.2 |
| 1 | R1 | JP2.8, SJ2.2 |
| 5 | R2 | JP2.6, SJ4.2 |

## U$41 · Matrix host

D2 through D10 and A0 to A3 reach selectable matrix links. SDA and SCL also appear on JP6.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | +3V | JP4.5 |
| 5V | +5V | JP4.4, MATRIX_PWR0.P$4 (P2) |
| 5V_ICSP | +5V | JP4.4, MATRIX_PWR0.P$4 (P2) |
| A0 | A0 | JP8.6, SJ6.1 |
| A1 | A1 | JP8.5, SJ12.2 |
| A2 | A2 | JP8.4, SJ7.1 |
| A3 | A3 | JP8.3, SJ13.2 |
| A4 | A4 | JP8.2 |
| A5 | A5 | JP8.1 |
| AREF | AREF | JP6.3 |
| D0 | D0 | JP1.8 |
| D1 | D1 | JP1.7 |
| D2 | D2 | JP1.6, SJ2.1 |
| D3 | D3 | JP1.5, SJ10.2 |
| D4 | D4 | JP1.4, SJ3.1 |
| D5 | D5 | JP1.3, SJ4.1 |
| D6 | D6 | JP1.2, SJ1.2 |
| D7 | D7 | JP1.1, SJ5.1 |
| D8 | D8 | JP6.10, SJ8.1 |
| D9 | D9 | JP6.9, SJ9.1 |
| D10 | D10 | JP6.8, SJ14.2 |
| D11 | D11 | JP6.7 |
| D12 | D12 | JP6.6 |
| D13 | D13 | JP6.5 |
| GND | GND | JP3.2, JP4.2, JP4.3, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1) |
| GND@1 | GND | JP3.2, JP4.2, JP4.3, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1) |
| GND@2 | GND | JP3.2, JP4.2, JP4.3, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1) |
| GND@3 | GND | JP3.2, JP4.2, JP4.3, JP6.4, JP15.4, MATRIX_PWR0.P$3 (P1), S4.3 (P), S4.4 (P1) |
| IOREF | IOREF | JP4.7 |
| MISO | MISO | — |
| MOSI | MOSI | — |
| SCK | SCK | — |
| SCL | SCL | JP6.1 |
| SDA | SDA | JP6.2 |
| VIN | VIN | JP4.1 |
| RESERVED | NC | JP4.8 |
| RESET | !RESET | JP4.6, S4.1 (S), S4.2 (S1) |
| RESET_ICSP | !RESET | JP4.6, S4.1 (S), S4.2 (S1) |
