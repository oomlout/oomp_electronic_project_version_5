# Adafruit Lo Ra Radio Bonnet with OLED · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · Antenna feed

ANT reaches U4 and X1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | U4.1P (ANT), X1.P (ANT) |

## CONN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5), SW1.A (P), SW1.A' (P1) |
| 19 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6), SW2.A (P), SW2.A' (P1) |
| 20 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12), SW3.A (P), SW3.A' (P1) |
| 21 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16) |
| 6 | GPIO17 | RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 7 | GPIO18 | RPI1.12 (GPIO18), RPI1.S12 (GPIO18) |
| 23 | GPIO19 | RPI1.35 (GPIO19), RPI1.S35 (GPIO19) |
| 24 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |
| 25 | GPIO21 | RPI1.40 (GPIO21), RPI1.S40 (GPIO21) |
| 9 | GPIO22 | DIO0.2, RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 10 | GPIO23 | DIO1.2, RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 11 | GPIO24 | DIO2.2, RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25), RST0.2 |
| 8 | GPIO27 | RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | LCD1.10 (SCL), RPI1.5 (SCL), RPI1.S5 (SCL) |
| 1 | SDA | LCD1.11 (SDA), RPI1.3 (SDA), RPI1.S3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 17 | SPI_CE1 | CS0.2, RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 14 | SPI_MISO | MISO0.2, RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 13 | SPI_MOSI | MOSI0.2, RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK), SCK0.2 |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP2 · Host rails

5.0V, RPI_3.3V and ground. Keep RPI_3.3V distinct from the local regulator output.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C2.1, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.1 (IN), U1.3 (EN) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), LCD1.7 (VSS), R3.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND) and 27 more in the pin evidence |
| 2 | RPI_3.3V | RPI1.1 (3.3V), RPI1.S1 (3.3V) |

## JP1 · Radio SPI

RFM_SCK, MOSI, MISO, select and reset reach U4 on the module side of the links.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RFM_CS | CS0.1, R5.3 (1), R5.4 (1), R5.5 (2), U4.13P (NSS) |
| 5 | RFM_MISO | MISO0.1, U4.10P (MISO) |
| 4 | RFM_MOSI | MOSI0.1, U4.11P (MOSI) |
| 1 | RFM_RST | R5.2 (1), RST0.1, U4.14P (RESET) |
| 3 | RFM_SCK | SCK0.1, U4.12P (SCK) |

## JP3 · Radio DIO

DIO0 through DIO4 reach U4. DIO0–2 have Pi links.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DIO0 | DIO0.1, U4.6P (DIO0) |
| 2 | DIO1 | DIO1.1, U4.7P (DIO1) |
| 1 | DIO2 | DIO2.1, U4.8P (DIO2) |
| 5 | DIO3 | U4.3P (DIO3) |
| 4 | DIO4 | U4.4P (DIO4) |

## RPI1 · Pi radio and OLED buses

Radio SPI and OLED SCL and SDA share the Pi rows. Check the fitted radio and links.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5.0V | C2.1, JP2.1, U1.1 (IN), U1.3 (EN) |
| 4 | 5.0V | C2.1, JP2.1, U1.1 (IN), U1.3 (EN) |
| S2 | 5.0V | C2.1, JP2.1, U1.1 (IN), U1.3 (EN) |
| S4 | 5.0V | C2.1, JP2.1, U1.1 (IN), U1.3 (EN) |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S14 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S20 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S25 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S30 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S34 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S39 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S6 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| S9 | GND | C1.2, C2.2, C3.2, C4.2, C8.1, C9.1, IC5.1 (GND), JP2.3, LCD1.7 (VSS), R3.1, SW1.B (S), SW1.B' (S1) and 12 more in the pin evidence |
| 29 | GPIO5 | CONN1.18, SW1.A (P), SW1.A' (P1) |
| S29 | GPIO5 | CONN1.18, SW1.A (P), SW1.A' (P1) |
| 31 | GPIO6 | CONN1.19, SW2.A (P), SW2.A' (P1) |
| S31 | GPIO6 | CONN1.19, SW2.A (P), SW2.A' (P1) |
| 32 | GPIO12 | CONN1.20, SW3.A (P), SW3.A' (P1) |
| S32 | GPIO12 | CONN1.20, SW3.A (P), SW3.A' (P1) |
| 33 | GPIO13 | CONN1.21 |
| S33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| S36 | GPIO16 | CONN1.22 |
| 12 | GPIO18 | CONN1.7 |
| S12 | GPIO18 | CONN1.7 |
| 35 | GPIO19 | CONN1.23 |
| S35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24 |
| S38 | GPIO20 | CONN1.24 |
| 40 | GPIO21 | CONN1.25 |
| S40 | GPIO21 | CONN1.25 |
| 15 | GPIO22 | CONN1.9, DIO0.2 |
| S15 | GPIO22 | CONN1.9, DIO0.2 |
| 16 | GPIO23 | CONN1.10, DIO1.2 |
| S16 | GPIO23 | CONN1.10, DIO1.2 |
| 18 | GPIO24 | CONN1.11, DIO2.2 |
| S18 | GPIO24 | CONN1.11, DIO2.2 |
| 22 | GPIO25 | CONN1.12, RST0.2 |
| S22 | GPIO25 | CONN1.12, RST0.2 |
| 37 | GPIO26 | — |
| S37 | GPIO26 | — |
| 7 | GPIO4 | CONN1.5 |
| S7 | GPIO4 | CONN1.5 |
| 11 | GPIO17 | CONN1.6 |
| S11 | GPIO17 | CONN1.6 |
| 13 | GPIO27 | CONN1.8 |
| S13 | GPIO27 | CONN1.8 |
| 1 | RPI_3.3V | JP2.2 |
| S1 | RPI_3.3V | JP2.2 |
| 17 | RPI_3.3V@2 | — |
| S17 | RPI_3.3V@2 | — |
| 10 | RXD | CONN1.4 |
| S10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, LCD1.10 (SCL) |
| S5 | SCL | CONN1.2, LCD1.10 (SCL) |
| 3 | SDA | CONN1.1, LCD1.11 (SDA) |
| S3 | SDA | CONN1.1, LCD1.11 (SDA) |
| 24 | SPI_CE0 | CONN1.16 |
| S24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17, CS0.2 |
| S26 | SPI_CE1 | CONN1.17, CS0.2 |
| 21 | SPI_MISO | CONN1.14, MISO0.2 |
| S21 | SPI_MISO | CONN1.14, MISO0.2 |
| 19 | SPI_MOSI | CONN1.13, MOSI0.2 |
| S19 | SPI_MOSI | CONN1.13, MOSI0.2 |
| 23 | SPI_SCLK | CONN1.15, SCK0.2 |
| S23 | SPI_SCLK | CONN1.15, SCK0.2 |
| 8 | TXD | CONN1.3 |
| S8 | TXD | CONN1.3 |
