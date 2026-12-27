# Adafruit EYESPI Pi Beret · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI2 · Pi display host

SPI and I²C reach X1. GPIO5, GPIO6 and GPIO13 take switches. GPIO18 drives BACKLITE.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, C21.1, CONN2.2 (V+), R1.2 (1), R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.6 (2), R2.7 (2), R2.8 (2), R4.1 and 4 more in the pin evidence |
| 17 | 3.3V | C1.2, C21.1, CONN2.2 (V+), R1.2 (1), R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.6 (2), R2.7 (2), R2.8 (2), R4.1 and 4 more in the pin evidence |
| S1 | 3.3V | C1.2, C21.1, CONN2.2 (V+), R1.2 (1), R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.6 (2), R2.7 (2), R2.8 (2), R4.1 and 4 more in the pin evidence |
| S17 | 3.3V | C1.2, C21.1, CONN2.2 (V+), R1.2 (1), R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.6 (2), R2.7 (2), R2.8 (2), R4.1 and 4 more in the pin evidence |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| S2 | 5.0V | — |
| S4 | 5.0V | — |
| 12 | BACKLITE | SJ1.1, X1.2 (BACKLITE) |
| S12 | BACKLITE | SJ1.1, X1.2 (BACKLITE) |
| 11 | BUSY | X1.16 (BUSY/TE) |
| S11 | BUSY | X1.16 (BUSY/TE) |
| 14 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 20 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 25 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 30 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 34 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 39 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 6 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 9 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S14 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S20 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S25 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S30 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S34 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S39 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S6 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| S9 | GND | C1.1, C21.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), SW1.P$1 (P), SW2.P$1 (P), SW3.S1, SW3.S2, X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 29 | GPIO5 | R2.2 (1), SW2.P$2 (S) |
| S29 | GPIO5 | R2.2 (1), SW2.P$2 (S) |
| 31 | GPIO6 | R2.3 (1), SW1.P$2 (S) |
| S31 | GPIO6 | R2.3 (1), SW1.P$2 (S) |
| 33 | GPIO13 | SW3.P1, SW3.P2 |
| S33 | GPIO13 | SW3.P1, SW3.P2 |
| 18 | IRQ | R4.4 (1), X1.15 (INT) |
| S18 | IRQ | R4.4 (1), X1.15 (INT) |
| 21 | MISO | X1.6 (MISO) |
| S21 | MISO | X1.6 (MISO) |
| 19 | MOSI | X1.5 (MOSI) |
| S19 | MOSI | X1.5 (MOSI) |
| 28 | — | — |
| S28 | — | — |
| 27 | — | — |
| S27 | — | — |
| 7 | — | — |
| S7 | — | — |
| 32 | — | — |
| S32 | — | — |
| 36 | — | — |
| S36 | — | — |
| 35 | — | — |
| S35 | — | — |
| 38 | — | — |
| S38 | — | — |
| 40 | — | — |
| S40 | — | — |
| 15 | — | — |
| S15 | — | — |
| 16 | — | — |
| S16 | — | — |
| 37 | — | — |
| S37 | — | — |
| 10 | — | — |
| S10 | — | — |
| 8 | — | — |
| S8 | — | — |
| 13 | RESET | R1.1, X1.8 (RESET) |
| S13 | RESET | R1.1, X1.8 (RESET) |
| 5 | SCL | CONN2.4 (SCL), R4.7 (2), X1.13 (SCL) |
| S5 | SCL | CONN2.4 (SCL), R4.7 (2), X1.13 (SCL) |
| 23 | SCLK | X1.4 (SCK) |
| S23 | SCLK | X1.4 (SCK) |
| 3 | SDA | CONN2.3 (SDA), R4.8 (2), X1.14 (SDA) |
| S3 | SDA | CONN2.3 (SDA), R4.8 (2), X1.14 (SDA) |
| 24 | TFT_CS | R1.4 (1), X1.9 (DISP_CS) |
| S24 | TFT_CS | R1.4 (1), X1.9 (DISP_CS) |
| 22 | TFT_DC | X1.7 (DC) |
| S22 | TFT_DC | X1.7 (DC) |
| 26 | TOUCH_CS | R4.3 (1), X1.12 (TS_CS) |
| S26 | TOUCH_CS | R4.3 (1), X1.12 (TS_CS) |
