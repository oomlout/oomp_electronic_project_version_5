# Adafruit 1.3in Color TFT Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI1 · Pi TFT interface

MOSI and SCLK accompany TFT_CS, TFT_DC, SCL and SDA. MISO has no other endpoint.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, C10.2, CONN1.2 (V+), DISPLAY1.1 (LEDA), DISPLAY1.4 (VDD), DISPLAY1.5 (VDDIO), DISPLAY1.6 (IM1/2), IC1.3 (VCC), R1.2, R3.2, R11.2, R12.2 and 4 more in the pin evidence |
| 17 | 3.3V | C1.2, C10.2, CONN1.2 (V+), DISPLAY1.1 (LEDA), DISPLAY1.4 (VDD), DISPLAY1.5 (VDDIO), DISPLAY1.6 (IM1/2), IC1.3 (VCC), R1.2, R3.2, R11.2, R12.2 and 4 more in the pin evidence |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| 14 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 20 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 25 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 30 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 34 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 39 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 6 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 9 | GND | C1.1, C10.1, CONN1.1 (GND), DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 11 more in the pin evidence |
| 7 | GPIO4 | R14.1, SW3.6 (IN) |
| 29 | GPIO5 | R11.1, SW2.A (P), SW2.A' (P1) |
| 31 | GPIO6 | R12.1, SW1.A (P), SW1.A' (P1) |
| 11 | GPIO17 | R16.2, SW3.1 (N) |
| 15 | GPIO22 | R18.2, SW3.3 (S) |
| 16 | GPIO23 | R13.1, SW3.5 (E) |
| 13 | GPIO27 | R3.1, SW3.2 (W) |
| 21 | MISO | — |
| 19 | MOSI | DISPLAY1.12 (SDI) |
| 5 | SCL | CONN1.4 (SCL) |
| 23 | SCLK | DISPLAY1.9 (D/~{C}) |
| 3 | SDA | CONN1.3 (SDA) |
| 24 | TFT_CS | DISPLAY1.8 (~{CS}) |
| 22 | TFT_DC | DISPLAY1.10 (WR) |
| 26 | CE1 | — |
| 28 | EECLK | — |
| 27 | EEDATA | — |
| 32 | GPIO12 | — |
| 33 | GPIO13 | — |
| 36 | GPIO16 | — |
| 12 | GPIO18 | — |
| 35 | GPIO19 | — |
| 38 | GPIO20 | — |
| 40 | GPIO21 | — |
| 18 | GPIO24 | — |
| 37 | TFT_LITE | Q3.1 (G), R2.2 |
| 10 | RXD | — |
| 8 | TXD | — |
