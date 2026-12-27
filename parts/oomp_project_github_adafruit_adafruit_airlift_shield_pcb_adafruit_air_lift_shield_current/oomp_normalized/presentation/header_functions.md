# Adafruit Air Lift Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Digital and bus

D8 to D13, SDA, SCL and AREF reach M1. Verify ICSP links separately.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | M1.AREF |
| 10 | D8 | M1.D8 |
| 9 | D9 | M1.D9 |
| 8 | D10 | CS_JMP0.1, M1.D10 |
| 7 | D11 | M1.D11, SJ7.2 |
| 6 | D12 | M1.D12, SJ5.2 |
| 5 | D13 | M1.D13, SJ6.2 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.1 (BGND), D1.2 (GGND), D1.3 (RGND), ECC1.4 (GND), IC1.3 (GND) and 16 more in the pin evidence |
| 1 | SCL | ECC1.6 (SCL), M1.SCL, R7.1 |
| 2 | SDA | ECC1.5 (SDA), M1.SDA, R8.1 |

## JP1 · Module control

ESP32_CS to U2.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP32_CS | CS_JMP0.2, R4.8 (2), U2.5 (2A) |

## JP10 · Signal contact

SCK to U2.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCK | SJ3.2, SJ6.1, U2.9 (4A) |

## JP11 · Signal contact

MOSI to U2.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MOSI | SJ4.2, SJ7.1, U2.7 (3A) |

## JP12 · Module control

SDCS to U2.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SDCS | R4.7 (2), SD_JMP0.2, U2.11 (5A) |

## JP13 · Signal contact

ESP_RX to U2.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP_RX | RX_JMP0.2, U2.14 (6A) |

## JP14 · Signal contact

ESP_TX to TX_JMP0.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP_TX | TX_JMP0.2, X2.35 (TXD0) |

## JP6 · Module control

ESP32_BUSY to IRQ_JMP0.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP32_BUSY | IRQ_JMP0.2, X2.9 (IO33/A1_5/X32N) |

## JP7 · Module control

ESP32_RESET to U2.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP32_RESET | R4.6 (2), RST_JMP0.2, U2.3 (1A) |

## JP8 · Module control

GPIO0 to G0_JMP0.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO0 | G0_JMP0.2, Q3.3 (D), R4.4 (1) |

## JP9 · Signal contact

MISO to IC1.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MISO | IC1.4 (Y), SJ2.2, SJ5.1, X1.7 (DATA_OUT) |

## JP4 · Analog fanout

A0 through A5 parallel M1.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | M1.A0 |
| 5 | A1 | M1.A1 |
| 4 | A2 | M1.A2 |
| 3 | A3 | M1.A3 |
| 2 | A4 | M1.A4 (A4/SDA) |
| 1 | A5 | M1.A5 (A5/SCL) |

## JP2 · GPIO access

D0 to D7 parallel M1. Check individual links before use.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | M1.D0, TX_JMP0.1 |
| 7 | D1 | M1.D1, RX_JMP0.1 |
| 6 | D2 | M1.D2 |
| 5 | D3 | M1.D3 |
| 4 | D4 | M1.D4, SD_JMP0.1 |
| 3 | D5 | M1.D5, RST_JMP0.1 |
| 2 | D6 | G0_JMP0.1, M1.D6 |
| 1 | D7 | IRQ_JMP0.1, M1.D7 |

## JP3 · Host power

VIN, +5V, +3V, VIOREF and reset parallel M1. NC connects to RESERVED.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V | M1.3V |
| 4 | +5V | C3.1, IC4.1 (VIN), IC4.3 (EN), M1.5V |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.1 (BGND), D1.2 (GGND), D1.3 (RGND), ECC1.4 (GND), IC1.3 (GND) and 15 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.1 (BGND), D1.2 (GGND), D1.3 (RGND), ECC1.4 (GND), IC1.3 (GND) and 15 more in the pin evidence |
| 8 | NC | M1.RESERVED |
| 6 | RESET | M1.RESET (/RESET), SW2.B (S), SW2.B' (S1) |
| 1 | VIN | M1.VIN |
| 7 | VIOREF | M1.IOREF, R4.1, R4.2 (1), R4.3 (1), R4.5 (2) |

## M1 · Arduino host

ICSP MISO, MOSI and SCK require link checks. SDA and SCL also reach JP5. Verify separate selects.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | +3V | JP3.5 |
| 5V | +5V | C3.1, IC4.1 (VIN), IC4.3 (EN), JP3.4 |
| A0 | A0 | JP4.6 |
| A1 | A1 | JP4.5 |
| A2 | A2 | JP4.4 |
| A3 | A3 | JP4.3 |
| A4 | A4 | JP4.2 |
| A5 | A5 | JP4.1 |
| AREF | AREF | JP5.3 |
| D0 | D0 | JP2.8, TX_JMP0.1 |
| D1 | D1 | JP2.7, RX_JMP0.1 |
| D2 | D2 | JP2.6 |
| D3 | D3 | JP2.5 |
| D4 | D4 | JP2.4, SD_JMP0.1 |
| D5 | D5 | JP2.3, RST_JMP0.1 |
| D6 | D6 | G0_JMP0.1, JP2.2 |
| D7 | D7 | IRQ_JMP0.1, JP2.1 |
| D8 | D8 | JP5.10 |
| D9 | D9 | JP5.9 |
| D10 | D10 | CS_JMP0.1, JP5.8 |
| D11 | D11 | JP5.7, SJ7.2 |
| D12 | D12 | JP5.6, SJ5.2 |
| D13 | D13 | JP5.5, SJ6.2 |
| GND | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.1 (BGND), D1.2 (GGND), D1.3 (RGND), ECC1.4 (GND), IC1.3 (GND) and 14 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.1 (BGND), D1.2 (GGND), D1.3 (RGND), ECC1.4 (GND), IC1.3 (GND) and 14 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.1 (BGND), D1.2 (GGND), D1.3 (RGND), ECC1.4 (GND), IC1.3 (GND) and 14 more in the pin evidence |
| MISO | MISO_ICSP | SJ2.1 |
| MOSI | MOSI_ICSP | SJ4.1 |
| RESET | RESET | JP3.6, SW2.B (S), SW2.B' (S1) |
| SCK | SCK_ICSP | SJ3.1 |
| SCL | SCL | ECC1.6 (SCL), JP5.1, R7.1 |
| SDA | SDA | ECC1.5 (SDA), JP5.2, R8.1 |
| VIN | VIN | JP3.1 |
| IOREF | VIOREF | JP3.7, R4.1, R4.2 (1), R4.3 (1), R4.5 (2) |
| 5V_ICSP | unconnected-(M1-5V-Pad5V_ICSP) | — |
| GND@2 | unconnected-(M1-GND-PadGND@2) | — |
| RESERVED | NC | JP3.8 |
| RESET_ICSP | unconnected-(M1-RST-PadRESET_ICSP) | — |
