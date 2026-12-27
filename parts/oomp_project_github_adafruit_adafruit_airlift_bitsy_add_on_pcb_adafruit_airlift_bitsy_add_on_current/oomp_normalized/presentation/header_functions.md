# Adafruit Airlift Bitsy Add On · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Module controls

SCL/SDA reach IC4. ESP_CS controls IC3. Check SJ6–8 for ETX, ERX and GPIO0.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | — |
| 9 | D7 | — |
| 8 | D9 | — |
| 13 | ERX | SJ7.2 |
| 6 | ESP_BUSY | U5.7 (GPIO33) |
| 4 | ESP_CS | IC3.1 (~{OE}), R2.8 (2), U5.28 (SPIV_CS/GPIO5) |
| 5 | ESP_RESET | U5.19 (RESET_N) |
| 14 | ETX | SJ6.2 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, IC3.3 (GND), IC4.4 (GND), R1.5 (2), R1.6 (2), R1.7 (2), SW2.A (P) and 18 more in the pin evidence |
| 7 | GPIO0 | SJ8.2 |
| 11 | SCL | IC4.6 (SCL), R2.3 (1) |
| 12 | SDA | IC4.5 (SDA), R2.4 (1) |
| 1 | VBAT | — |
| 3 | VBUS | — |

## JP4 · Radio SPI

MOSI and SCK reach U5. MISO returns via IC3 alongside host GPIO.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, IC3.5 (VCC), IC4.8 (VCC), R2.1, R2.5 (2), R2.6 (2), U5.10 (VCC) and 1 more in the pin evidence |
| 10 | A0 | — |
| 9 | A1 | — |
| 8 | A2 | — |
| 7 | A3 | — |
| 6 | A4 | — |
| 5 | A5 | — |
| 12 | AREF | — |
| 1 | D2 | — |
| 2 | MISO | IC3.4 (Y) |
| 3 | MOSI | U5.31 (JTMS/GPIO14) |
| 4 | SCK | U5.29 (SPIV_CLK/GPIO18) |
| 11 | VHI | — |
| 14 | ~{RESET} | SW2.B (S), SW2.B' (S1) |
