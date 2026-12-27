# Adafruit Triple LED Matrix Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## M1 · RGB matrix

Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADDR_A | M2.9, M3.9, U3.12 (B7) |
| 10 | ADDR_B | M2.10, M3.10, U3.11 (B8) |
| 11 | ADDR_C | M2.11, M3.11, U5.18 (B1) |
| 12 | ADDR_D | M2.12, M3.12, U5.15 (B4) |
| 4 | ADDR_E_4 | M2.4, M3.4, SW1.P1 |
| 8 | ADDR_E_8 | M2.8, M3.8, SW1.P2 |
| 13 | CLK | M2.13, M3.13, U3.15 (B4) |
| 16 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M2.16, M3.16, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 26 more in the pin evidence |
| 14 | LAT | M2.14, M3.14, U3.18 (B1) |
| 3 | M1_B1 | U5.12 (B7) |
| 7 | M1_B2 | U5.17 (B2) |
| 2 | M1_G1 | U3.13 (B6) |
| 6 | M1_G2 | U5.16 (B3) |
| 1 | M1_R1 | U5.14 (B5) |
| 5 | M1_R2 | U5.13 (B6) |
| 15 | OE | M2.15, M3.15, U3.14 (B5) |

## M2 · RGB matrix

Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADDR_A | M1.9, M3.9, U3.12 (B7) |
| 10 | ADDR_B | M1.10, M3.10, U3.11 (B8) |
| 11 | ADDR_C | M1.11, M3.11, U5.18 (B1) |
| 12 | ADDR_D | M1.12, M3.12, U5.15 (B4) |
| 4 | ADDR_E_4 | M1.4, M3.4, SW1.P1 |
| 8 | ADDR_E_8 | M1.8, M3.8, SW1.P2 |
| 13 | CLK | M1.13, M3.13, U3.15 (B4) |
| 16 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M3.16, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 26 more in the pin evidence |
| 14 | LAT | M1.14, M3.14, U3.18 (B1) |
| 3 | M3_B1 | U2.17 (B2) |
| 7 | M3_B2 | U1.11 (B8) |
| 2 | M3_G1 | U2.18 (B1) |
| 6 | M3_G2 | U1.15 (B4) |
| 1 | M3_R1 | U3.17 (B2) |
| 5 | M3_R2 | U1.12 (B7) |
| 15 | OE | M1.15, M3.15, U3.14 (B5) |

## M3 · RGB matrix

Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADDR_A | M1.9, M2.9, U3.12 (B7) |
| 10 | ADDR_B | M1.10, M2.10, U3.11 (B8) |
| 11 | ADDR_C | M1.11, M2.11, U5.18 (B1) |
| 12 | ADDR_D | M1.12, M2.12, U5.15 (B4) |
| 4 | ADDR_E_4 | M1.4, M2.4, SW1.P1 |
| 8 | ADDR_E_8 | M1.8, M2.8, SW1.P2 |
| 13 | CLK | M1.13, M2.13, U3.15 (B4) |
| 16 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 26 more in the pin evidence |
| 14 | LAT | M1.14, M2.14, U3.18 (B1) |
| 3 | M2_B1 | U1.18 (B1) |
| 7 | M2_B2 | U1.13 (B6) |
| 2 | M2_G1 | U5.11 (B8) |
| 6 | M2_G2 | U1.16 (B3) |
| 1 | M2_R1 | U1.17 (B2) |
| 5 | M2_R2 | U1.14 (B5) |
| 15 | OE | M1.15, M2.15, U3.14 (B5) |

## JP1 · Power rails

Shared contacts on +5V, 3.3V, GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.1 (T/R), U1.20 (VCC), U2.1 (T/R), U2.20 (VCC), U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 2 | 3.3V | CONN1.2 (V+), RPI1.1 (3.3V), RPI1.17 (3.3V), RPI1.S1 (3.3V), RPI1.S17 (3.3V) |
| 3 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), M1.16, M2.16, M3.16, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 26 more in the pin evidence |

## RPI1 · Pi matrix display I/O

Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | JP1.1, U1.1 (T/R), U1.20 (VCC), U2.1 (T/R), U2.20 (VCC), U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 4 | +5V | JP1.1, U1.1 (T/R), U1.20 (VCC), U2.1 (T/R), U2.20 (VCC), U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| S2 | +5V | JP1.1, U1.1 (T/R), U1.20 (VCC), U2.1 (T/R), U2.20 (VCC), U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| S4 | +5V | JP1.1, U1.1 (T/R), U1.20 (VCC), U2.1 (T/R), U2.20 (VCC), U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 1 | 3.3V | CONN1.2 (V+), JP1.2 |
| 17 | 3.3V | CONN1.2 (V+), JP1.2 |
| S1 | 3.3V | CONN1.2 (V+), JP1.2 |
| S17 | 3.3V | CONN1.2 (V+), JP1.2 |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 20 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 25 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 30 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 34 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 39 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 6 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 9 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S14 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S20 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S25 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S30 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S34 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S39 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S6 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| S9 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP1.3, M1.16, M2.16, M3.16, SW1.O2, SW1.S1, U1.10 (GND), U1.19 (/OE), U2.10 (GND) and 11 more in the pin evidence |
| 7 | GPIO4 | U3.2 (A1) |
| S7 | GPIO4 | U3.2 (A1) |
| 29 | GPIO5 | U5.9 (A8) |
| S29 | GPIO5 | U5.9 (A8) |
| 31 | GPIO6 | U1.2 (A1) |
| S31 | GPIO6 | U1.2 (A1) |
| 32 | GPIO12 | U1.3 (A2) |
| S32 | GPIO12 | U1.3 (A2) |
| 33 | GPIO13 | U1.4 (A3) |
| S33 | GPIO13 | U1.4 (A3) |
| 36 | GPIO16 | U1.5 (A4) |
| S36 | GPIO16 | U1.5 (A4) |
| 11 | GPIO17 | U3.5 (A4) |
| S11 | GPIO17 | U3.5 (A4) |
| 12 | GPIO18 | U3.6 (A5) |
| S12 | GPIO18 | U3.6 (A5) |
| 35 | GPIO19 | U1.6 (A5) |
| S35 | GPIO19 | U1.6 (A5) |
| 38 | GPIO20 | U1.7 (A6) |
| S38 | GPIO20 | U1.7 (A6) |
| 40 | GPIO21 | U1.9 (A8) |
| S40 | GPIO21 | U1.9 (A8) |
| 15 | GPIO22 | U3.8 (A7) |
| S15 | GPIO22 | U3.8 (A7) |
| 16 | GPIO23 | U3.9 (A8) |
| S16 | GPIO23 | U3.9 (A8) |
| 18 | GPIO24 | U5.2 (A1) |
| S18 | GPIO24 | U5.2 (A1) |
| 22 | GPIO25 | U5.5 (A4) |
| S22 | GPIO25 | U5.5 (A4) |
| 37 | GPIO26 | U1.8 (A7) |
| S37 | GPIO26 | U1.8 (A7) |
| 13 | GPIO27 | U3.7 (A6) |
| S13 | GPIO27 | U3.7 (A6) |
| 10 | RXD | U3.4 (A3) |
| S10 | RXD | U3.4 (A3) |
| 5 | SCL | CONN1.4 (SCL), U2.3 (A2) |
| S5 | SCL | CONN1.4 (SCL), U2.3 (A2) |
| 3 | SDA | CONN1.3 (SDA), U2.2 (A1) |
| S3 | SDA | CONN1.3 (SDA), U2.2 (A1) |
| 24 | SPI_CE0 | U5.7 (A6) |
| S24 | SPI_CE0 | U5.7 (A6) |
| 26 | SPI_CE1 | U5.8 (A7) |
| S26 | SPI_CE1 | U5.8 (A7) |
| 21 | SPI_MISO | U5.4 (A3) |
| S21 | SPI_MISO | U5.4 (A3) |
| 19 | SPI_MOSI | U5.3 (A2) |
| S19 | SPI_MOSI | U5.3 (A2) |
| 23 | SPI_SCLK | U5.6 (A5) |
| S23 | SPI_SCLK | U5.6 (A5) |
| 8 | TXD | U3.3 (A2) |
| S8 | TXD | U3.3 (A2) |
