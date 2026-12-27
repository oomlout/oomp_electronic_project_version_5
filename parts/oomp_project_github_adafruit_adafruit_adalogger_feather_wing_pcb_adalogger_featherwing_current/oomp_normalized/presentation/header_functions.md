# adalogger featherwing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · RTC and select

SCL and SDA reach IC1. CS may reach SD_CS via SJ1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | CS | MS1.22 (GPIO10), SJ1.1 |
| 9 | H | MS1.19 (GPIO5) |
| 8 | I | MS1.20 (GPIO6) |
| 7 | J | MS1.21 (GPIO9) |
| 5 | L | MS1.23 (GPIO11) |
| 4 | M | MS1.24 (GPIO12) |
| 3 | N | MS1.25 (GPIO13) |
| 1 | Net-(MS1-EN) | MS1.27 (EN) |
| 10 | SCL | IC1.6 (SCL), MS1.18 (GPIOSCL), R2.1 |
| 11 | SDA | IC1.5 (SDA), MS1.17 (GPIOSDA), R1.1 |
| 2 | USB | MS1.26 (USB) |

## JP2 · Feather I/O

SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C2.1, MS1.2 (3V), R1.2, R2.2, R3.2, R4.1, X4.4 (SD_VDD) |
| 12 | A | MS1.5 (GPIOA0) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | B1.-, C1.2, C2.2, IC1.4 (VSS), MS1.4 (GND), SW1.A (P), SW1.A' (P1), X4.6 (GND), X4.MT1 (GND), X4.MT2 (GND) |
| 4 | MISO | MS1.13 (GPIOMISO), X4.7 (DATA_OUT) |
| 5 | MOSI | MS1.12 (GPIOMOSI), X4.3 (DATA_IN) |
| 16 | RESET | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK), X4.5 (SCLK) |
| 2 | TX | MS1.15 (GPIOTX) |

## INT1 · RTC alert

IC1 INT1/CLK reaches this pad.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | IC1.7 (~{INT1/CLK}) |

## JP3 · Host battery

VBAT goes directly to MS1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | MS1.28 (VBAT) |

## SDCS0 · Card select

SD_CS goes to X4 and R3. SJ1 may link it to GPIO10.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SD_CS | R3.1, SJ1.2, X4.2 (CS) |

## MS1 · Feather host

I²C reaches IC1. SPI reaches X4 with selectable CS. RX and TX pass through JP2.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, JP2.15, R1.2, R2.2, R3.2, R4.1, X4.4 (SD_VDD) |
| 5 | A | JP2.12 |
| 3 | AREF | JP2.14 |
| 6 | B | JP2.11 |
| 7 | C | JP2.10 |
| 22 | CS | JP1.6, SJ1.1 |
| 8 | D | JP2.9 |
| 9 | E | JP2.8 |
| 10 | F | JP2.7 |
| 16 | G | JP2.1 |
| 4 | GND | B1.-, C1.2, C2.2, IC1.4 (VSS), JP2.13, SW1.A (P), SW1.A' (P1), X4.6 (GND), X4.MT1 (GND), X4.MT2 (GND) |
| 19 | H | JP1.9 |
| 20 | I | JP1.8 |
| 21 | J | JP1.7 |
| 23 | L | JP1.5 |
| 24 | M | JP1.4 |
| 13 | MISO | JP2.4, X4.7 (DATA_OUT) |
| 12 | MOSI | JP2.5, X4.3 (DATA_IN) |
| 25 | N | JP1.3 |
| 27 | Net-(MS1-EN) | JP1.1 |
| 1 | RESET | JP2.16, SW1.B (S), SW1.B' (S1) |
| 14 | RX | JP2.3 |
| 11 | SCK | JP2.6, X4.5 (SCLK) |
| 18 | SCL | IC1.6 (SCL), JP1.10, R2.1 |
| 17 | SDA | IC1.5 (SDA), JP1.11, R1.1 |
| 15 | TX | JP2.2 |
| 26 | USB | JP1.2 |
| 28 | VBAT | JP3.1 |
