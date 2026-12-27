# Adafruit Bluefruit LE Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## M1 · Arduino radio interface

ICSP clock and data share the shield rows with D11 to D13 and radio control lines.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | +3V | JP3.5 |
| 5V | +5V | C3.1, IC4.1 (VIN), IC4.3 (EN), JP3.4, R3.1 |
| A0 | A0 | JP4.6 |
| A1 | A1 | JP4.5 |
| A2 | A2 | JP4.4 |
| A3 | A3 | JP4.3 |
| A4 | A4 | JP4.2 |
| A5 | A5 | JP4.1 |
| AREF | AREF | JP5.3 |
| D4 | D4 | JP2.4, RST_JMP0.1 |
| D7 | D7 | IRQ_JMP0.1, JP2.1 |
| D8 | D8 | CS_JMP0.1, JP5.10 |
| D11 | D11 | JP5.7, SJ7.2 |
| D12 | D12 | JP5.6, SJ5.2 |
| D13 | D13 | JP5.5, SJ6.2 |
| GND | GND | C1.2, C2.2, C3.2, D1.C, D2.C, IC1.2 (GND), IC4.2 (GND), JP3.2, JP3.3, JP5.4, SW1.B (S), SW1.B' (S1) and 8 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, D1.C, D2.C, IC1.2 (GND), IC4.2 (GND), JP3.2, JP3.3, JP5.4, SW1.B (S), SW1.B' (S1) and 8 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, D1.C, D2.C, IC1.2 (GND), IC4.2 (GND), JP3.2, JP3.3, JP5.4, SW1.B (S), SW1.B' (S1) and 8 more in the pin evidence |
| IOREF | IOREF | JP3.7 |
| MISO | MISO_ICSP | SJ2.1 |
| MOSI | MOSI_ICSP | SJ4.1 |
| D6 | N$11 | JP2.2 |
| D5 | N$12 | JP2.3 |
| D3 | N$14 | JP2.5 |
| D2 | N$15 | JP2.6 |
| D1 | N$16 | JP2.7 |
| D0 | N$17 | JP2.8 |
| D10 | N$36 | JP5.8 |
| D9 | N$37 | JP5.9 |
| RESET | RESET | JP3.6, SW2.B (S), SW2.B' (S1) |
| SCK | SCK_ICSP | SJ3.1 |
| SCL | SCL | JP5.1 |
| SDA | SDA | JP5.2 |
| VIN | VIN | JP3.1 |
| 5V_ICSP | unconnected-(M1-5V-Pad5V_ICSP) | — |
| GND@2 | unconnected-(M1-GND-PadGND@2) | — |
| RESERVED | NC | JP3.8 |
| RESET_ICSP | unconnected-(M1-RST-PadRESET_ICSP) | — |

## JP5 · Arduino bus row

SCL/SDA are host taps. D11–13 reach SPI through links. D8 can select BLE.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | M1.AREF |
| 10 | D8 | CS_JMP0.1, M1.D8 |
| 7 | D11 | M1.D11, SJ7.2 |
| 6 | D12 | M1.D12, SJ5.2 |
| 5 | D13 | M1.D13, SJ6.2 |
| 4 | GND | C1.2, C2.2, C3.2, D1.C, D2.C, IC1.2 (GND), IC4.2 (GND), JP3.2, JP3.3, M1.GND, M1.GND@1 (GND), M1.GND@3 (GND) and 10 more in the pin evidence |
| 8 | N$36 | M1.D10 |
| 9 | N$37 | M1.D9 |
| 1 | SCL | M1.SCL |
| 2 | SDA | M1.SDA |

## JP1 · Control contacts

BLE_CS reaches the selectable radio interface.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BLE_CS | CS_JMP0.2, D3.C |

## JP10 · Control contacts

SCK reaches the selectable radio interface.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCK | IC1.1 (1A), SJ3.2, SJ6.1 |

## JP11 · Control contacts

MOSI reaches the selectable radio interface.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MOSI | IC1.3 (2A), SJ4.2, SJ7.1 |

## JP6 · Control contacts

BLE_IRQ reaches the selectable radio interface.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BLE_IRQ | IRQ_JMP0.2, U1.8 (P0.25) |

## JP7 · Control contacts

BLE_RST reaches the selectable radio interface.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BLE_RST | Q1.3 (D), R3.2, RST_JMP0.2 |

## JP9 · Control contacts

MISO reaches the selectable radio interface.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MISO | SJ2.2, SJ5.1, U1.5 (P0.22) |

## JP4 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | M1.A0 |
| 5 | A1 | M1.A1 |
| 4 | A2 | M1.A2 |
| 3 | A3 | M1.A3 |
| 2 | A4 | M1.A4 (A4/SDA) |
| 1 | A5 | M1.A5 (A5/SCL) |

## JP2 · Digital I/O

D4 and D7 can reach BLE reset and IRQ.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D4 | M1.D4, RST_JMP0.1 |
| 1 | D7 | IRQ_JMP0.1, M1.D7 |
| 2 | N$11 | M1.D6 |
| 3 | N$12 | M1.D5 |
| 5 | N$14 | M1.D3 |
| 6 | N$15 | M1.D2 |
| 7 | N$16 | M1.D1 |
| 8 | N$17 | M1.D0 |

## JP3 · Power and control

VIN, IOREF, +3V, +5V and reset reach M1.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V | M1.3V |
| 4 | +5V | C3.1, IC4.1 (VIN), IC4.3 (EN), M1.5V, R3.1 |
| 2 | GND | C1.2, C2.2, C3.2, D1.C, D2.C, IC1.2 (GND), IC4.2 (GND), JP5.4, M1.GND, M1.GND@1 (GND), M1.GND@3 (GND), SW1.B (S) and 9 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, D1.C, D2.C, IC1.2 (GND), IC4.2 (GND), JP5.4, M1.GND, M1.GND@1 (GND), M1.GND@3 (GND), SW1.B (S) and 9 more in the pin evidence |
| 7 | IOREF | M1.IOREF |
| 8 | NC | M1.RESERVED |
| 6 | RESET | M1.RESET (/RESET), SW2.B (S), SW2.B' (S1) |
| 1 | VIN | M1.VIN |

## JP8 · Radio debug

SWCLK, SWDIO/RST and FCTRYRST reach U1.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | FCTRYRST | U1.34 (P0.16) |
| 3 | SWCLK | U1.36 (SWCLK) |
| 2 | SWDIO/RST | Q1.2 (S), R4.2, U1.35 (SWDIO/NRESET) |
