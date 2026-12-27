# Adafruit ISM330 DHCX + LIS3 MDL Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** The PCB legend and title identify ISM330DHCX. U$35 is LSM6DSOX with no value override. Confirm the fitted IMU and pinout.

## JP2 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 10 | H | MS1.19 (GPIO5) |
| 9 | I | MS1.20 (GPIO6) |
| 8 | J | MS1.21 (GPIO9) |
| 7 | K | MS1.22 (GPIO10) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | CONN4.4 (SCL), IC1.1 (SCL), MS1.18 (GPIOSCL), R1.1, U$35.13 (SCL) |
| 12 | SDA | CONN4.3 (SDA), IC1.11 (SDA), MS1.17 (GPIOSDA), R7.1, U$35.14 (SDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## MS1 · Feather sensor bus

SCL and SDA carry sensor traffic alongside the 3.3 V rail and ground.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C5.1, CONN4.2 (V+), IC1.5 (VDD), IC1.6 (VDDIO), JP3.15, R1.2, R2.2, R5.2, R7.2, SJ1.2 and 3 more in the pin evidence |
| 5 | A | JP3.12 |
| 3 | AREF | JP3.14 |
| 6 | B | JP3.11 |
| 7 | C | JP3.10 |
| 8 | D | JP3.9 |
| 9 | E | JP3.8 |
| 27 | EN | JP2.2 |
| 10 | F | JP3.7 |
| 16 | G | JP3.1 |
| 4 | GND | C1.2, C2.2, C4.2, C5.2, CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.12 (GND), IC1.2 (GND), IC1.3 (GND), JP3.13, R3.1 and 5 more in the pin evidence |
| 19 | H | JP2.10 |
| 20 | I | JP2.9 |
| 21 | J | JP2.8 |
| 22 | K | JP2.7 |
| 23 | L | JP2.6 |
| 24 | M | JP2.5 |
| 13 | MISO | JP3.4 |
| 12 | MOSI | JP3.5 |
| 25 | N | JP2.4 |
| 1 | RESET | JP3.16, SW1.A (P), SW1.A' (P1) |
| 14 | RX | JP3.3 |
| 11 | SCK | JP3.6 |
| 18 | SCL | CONN4.4 (SCL), IC1.1 (SCL), JP2.11, R1.1, U$35.13 (SCL) |
| 17 | SDA | CONN4.3 (SDA), IC1.11 (SDA), JP2.12, R7.1, U$35.14 (SDA) |
| 15 | TX | JP3.2 |
| 26 | USB | JP2.3 |
| 28 | VBAT | JP2.1 |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, C5.1, CONN4.2 (V+), IC1.5 (VDD), IC1.6 (VDDIO), MS1.2 (3V), R1.2, R2.2, R5.2, R7.2, SJ1.2 and 3 more in the pin evidence |
| 12 | A | MS1.5 (GPIOA0) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C2.2, C4.2, C5.2, CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.12 (GND), IC1.2 (GND), IC1.3 (GND), MS1.4 (GND), R3.1 and 5 more in the pin evidence |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 16 | RESET | MS1.1 (~{RESET}), SW1.A (P), SW1.A' (P1) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX) |

## JP1 · Control contacts

AD_AG, CS_AG and INT1/2 reach U$35.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AD_AG | R4.2, SJ2.1, U$35.1 (SDO) |
| 4 | CS_AG | R5.1, U$35.12 (CS) |
| 1 | INT1 | U$35.4 (INT1) |
| 2 | INT2 | U$35.9 (INT2) |

## JP4 · Auxiliary interface

SCX and SDX reach SCL_EX and SDA_EX. OCS_AUX and SDO_AUX share the row. Check mode.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | OCS_EX | U$35.10 (OCS_AUX) |
| 2 | SCL_EX | U$35.3 (SCX) |
| 1 | SDA_EX | U$35.2 (SDX) |
| 3 | SDO_EX | U$35.11 (SDO_AUX) |

## MAG_HDR0 · Control contacts

AD_M, CS_M, DRDY and INTM reach IC1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AD_M | IC1.9 (SDO), R3.2, SJ1.1 |
| 4 | CS_M | IC1.10 (CS), R2.1 |
| 2 | DRDY | IC1.8 (DRDY) |
| 1 | INTM | IC1.7 (INT) |
