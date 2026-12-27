# Photon Micro OLED Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · OLED interface

SJ8 and SJ10 choose MOSI and SCK or SDA and SCL. D7 resets the panel. Check BS straps.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header/photon`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | D0/SDA | R5.2, SJ8.1 |
| D0 | D0/SDA | R5.2, SJ8.1 |
| 14 | D1/SCL | R7.2, SJ10.1 |
| D1 | D1/SCL | R7.2, SJ10.1 |
| 15 | D2 | — |
| D2 | D2 | — |
| 16 | D3 | — |
| D3 | D3 | — |
| 17 | D4 | — |
| D4 | D4 | — |
| 18 | D5 | — |
| D5 | D5 | — |
| 19 | D6 | OLED1.13 (D/~{C}), SJ4.2 |
| D6 | D6 | OLED1.13 (D/~{C}), SJ4.2 |
| 20 | D7 | OLED1.12 (~{RESET}) |
| D7 | D7 | OLED1.12 (~{RESET}) |
| 2 | GND | C1.2, C4.2, C5.2, C6.2, OLED1.1 (GND), OLED1.27 (VLSS), OLED1.28 (GND), OLED1.7 (VSS), R1.1, SJ1.3, SJ2.3, SJ4.1 |
| 21 | GND | C1.2, C4.2, C5.2, C6.2, OLED1.1 (GND), OLED1.27 (VLSS), OLED1.28 (GND), OLED1.7 (VSS), R1.1, SJ1.3, SJ2.3, SJ4.1 |
| GND@0 | GND | C1.2, C4.2, C5.2, C6.2, OLED1.1 (GND), OLED1.27 (VLSS), OLED1.28 (GND), OLED1.7 (VSS), R1.1, SJ1.3, SJ2.3, SJ4.1 |
| GND@2 | GND | C1.2, C4.2, C5.2, C6.2, OLED1.1 (GND), OLED1.27 (VLSS), OLED1.28 (GND), OLED1.7 (VSS), R1.1, SJ1.3, SJ2.3, SJ4.1 |
| 8 | MISO | — |
| A4 | MISO | — |
| 7 | MOSI | SJ8.3 |
| A5 | MOSI | SJ8.3 |
| 12 | — | — |
| A0 | — | — |
| 11 | — | — |
| A1 | — | — |
| 6 | — | — |
| DAC | — | — |
| 4 | — | — |
| RX | — | — |
| 3 | — | — |
| TX | — | — |
| 1 | — | — |
| VIN | — | — |
| 5 | — | — |
| WKP | — | — |
| 23 | RESET | — |
| RST | RESET | — |
| 9 | SCK | SJ10.3 |
| A3 | SCK | SJ10.3 |
| 10 | SS | OLED1.11 (~{CS}) |
| A2 | SS | OLED1.11 (~{CS}) |
| 22 | VBAT_PHOTON | — |
| VBAT | VBAT_PHOTON | — |
| 24 | VDD | C4.1, OLED1.8 (VDD), R2.2, R5.1, R7.1, SJ3.2 |
| 3V3 | VDD | C4.1, OLED1.8 (VDD), R2.2, R5.1, R7.1, SJ3.2 |
