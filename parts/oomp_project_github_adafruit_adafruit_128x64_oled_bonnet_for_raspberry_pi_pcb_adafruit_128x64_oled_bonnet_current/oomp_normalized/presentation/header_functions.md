# Adafruit 128x64 OLED Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI1 · Pi OLED control

SCL and SDA serve the OLED alongside 3.3 V and ground. The 5 V label has no other endpoint.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C6.2, C7.2, IC1.3 (VCC), R1.2, U1.11 (BS1), U1.13 (/CS), U1.6 (VBAT), U1.9 (VDD) |
| 17 | 3.3V | C2.1, C6.2, C7.2, IC1.3 (VCC), R1.2, U1.11 (BS1), U1.13 (/CS), U1.6 (VBAT), U1.9 (VDD) |
| S1 | 3.3V | C2.1, C6.2, C7.2, IC1.3 (VCC), R1.2, U1.11 (BS1), U1.13 (/CS), U1.6 (VBAT), U1.9 (VDD) |
| S17 | 3.3V | C2.1, C6.2, C7.2, IC1.3 (VCC), R1.2, U1.11 (BS1), U1.13 (/CS), U1.6 (VBAT), U1.9 (VDD) |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| S2 | 5.0V | — |
| S4 | 5.0V | — |
| 14 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 20 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 25 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 30 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 34 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 39 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 6 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 9 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S14 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S20 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S25 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S30 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S34 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S39 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S6 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| S9 | GND | C2.2, C5.1, C6.1, C7.1, C8.1, IC1.1 (GND), R3.1, SW1.B (S), SW1.B' (S1), SW2.B (S), SW2.B' (S1), SW3.4 (COM) and 7 more in the pin evidence |
| 7 | GPIO4 | SW3.6 (IN) |
| S7 | GPIO4 | SW3.6 (IN) |
| 29 | GPIO5 | SW2.A (P), SW2.A' (P1) |
| S29 | GPIO5 | SW2.A (P), SW2.A' (P1) |
| 31 | GPIO6 | SW1.A (P), SW1.A' (P1) |
| S31 | GPIO6 | SW1.A (P), SW1.A' (P1) |
| 11 | GPIO17 | SW3.1 (N) |
| S11 | GPIO17 | SW3.1 (N) |
| 15 | GPIO22 | SW3.3 (S) |
| S15 | GPIO22 | SW3.3 (S) |
| 16 | GPIO23 | SW3.5 (E) |
| S16 | GPIO23 | SW3.5 (E) |
| 13 | GPIO27 | SW3.2 (W) |
| S13 | GPIO27 | SW3.2 (W) |
| 24 | — | — |
| S24 | — | — |
| 26 | — | — |
| S26 | — | — |
| 28 | — | — |
| S28 | — | — |
| 27 | — | — |
| S27 | — | — |
| 32 | — | — |
| S32 | — | — |
| 33 | — | — |
| S33 | — | — |
| 36 | — | — |
| S36 | — | — |
| 12 | — | — |
| S12 | — | — |
| 35 | — | — |
| S35 | — | — |
| 38 | — | — |
| S38 | — | — |
| 40 | — | — |
| S40 | — | — |
| 18 | — | — |
| S18 | — | — |
| 22 | — | — |
| S22 | — | — |
| 37 | — | — |
| S37 | — | — |
| 10 | — | — |
| S10 | — | — |
| 21 | — | — |
| S21 | — | — |
| 19 | — | — |
| S19 | — | — |
| 23 | — | — |
| S23 | — | — |
| 8 | — | — |
| S8 | — | — |
| 5 | SCL | U1.18 (D0/SPI_SCLK/I2C_SCK) |
| S5 | SCL | U1.18 (D0/SPI_SCLK/I2C_SCK) |
| 3 | SDA | U1.19 (D1/SPI_SDIN/I2C_SDA), U1.20 (D2/I2C_SDA) |
| S3 | SDA | U1.19 (D1/SPI_SDIN/I2C_SDA), U1.20 (D2/I2C_SDA) |
