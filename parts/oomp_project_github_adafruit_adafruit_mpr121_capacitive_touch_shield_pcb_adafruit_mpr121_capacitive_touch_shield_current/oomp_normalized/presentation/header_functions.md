# Adafruit MPR121 Capacitive Touch Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$41 · Arduino touch interface

SCL and SDA serve the touch controller alongside A0 to A5, D0 to D13 and reset.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | +3V | JP4.5 |
| 5V | +5V | C5.1, JP4.4, SJ1.1, U4.1 (IN), U4.3 (EN) |
| A0 | A0 | JP8.6 |
| A1 | A1 | JP8.5 |
| A2 | A2 | JP8.4 |
| A3 | A3 | JP8.3 |
| A4 | A4 | JP8.2 |
| A5 | A5 | JP8.1 |
| AREF | AREF | JP6.3 |
| D0 | D0 | JP1.8 |
| D1 | D1 | JP1.7 |
| D2 | D2 | JP1.6 |
| D3 | D3 | JP1.5 |
| D4 | D4 | JP1.4 |
| D5 | D5 | JP1.3 |
| D6 | D6 | JP1.2 |
| D7 | D7 | JP1.1 |
| D8 | D8 | JP6.10 |
| D9 | D9 | JP6.9 |
| D10 | D10 | JP6.8 |
| D11 | D11 | JP6.7 |
| D12 | D12 | JP6.6 |
| D13 | D13 | JP6.5 |
| GND | GND | C2.2, C3.2, C4.2, C5.2, JP4.2, JP4.3, JP6.4, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U2.6 (VSS) and 1 more in the pin evidence |
| GND@1 | GND | C2.2, C3.2, C4.2, C5.2, JP4.2, JP4.3, JP6.4, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U2.6 (VSS) and 1 more in the pin evidence |
| GND@2 | GND | C2.2, C3.2, C4.2, C5.2, JP4.2, JP4.3, JP6.4, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U2.6 (VSS) and 1 more in the pin evidence |
| GND@3 | GND | C2.2, C3.2, C4.2, C5.2, JP4.2, JP4.3, JP6.4, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U2.6 (VSS) and 1 more in the pin evidence |
| SCL | SCL | JP6.1, Q2.3 (D), R4.1 |
| SDA | SDA | JP6.2, Q1.3 (D), R2.1 |
| IOREF | VCCIO | JP4.7, R2.2, R4.2, SJ1.2 |
| VIN | VIN | JP4.1 |
| 5V_ICSP | unconnected-(U$41-5V-Pad5V_ICSP) | — |
| MISO | unconnected-(U$41-PadMISO) | — |
| MOSI | unconnected-(U$41-PadMOSI) | — |
| RESERVED | NC | JP4.8 |
| SCK | unconnected-(U$41-PadSCK) | — |
| RESET_ICSP | unconnected-(U$41-RST-PadRESET_ICSP) | — |
| RESET | !RESET | JP4.6, SW2.A (P), SW2.A' (P1) |

## JP6 · Touch bus

SCL and SDA reach the shifters alongside D8–13.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | U$41.AREF |
| 10 | D8 | U$41.D8 |
| 9 | D9 | U$41.D9 |
| 8 | D10 | U$41.D10 |
| 7 | D11 | U$41.D11 |
| 6 | D12 | U$41.D12 |
| 5 | D13 | U$41.D13 |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, JP4.2, JP4.3, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U$41.GND, U$41.GND@1 (GND) and 4 more in the pin evidence |
| 1 | SCL | Q2.3 (D), R4.1, U$41.SCL |
| 2 | SDA | Q1.3 (D), R2.1, U$41.SDA |

## ADDR0 · Control contacts

ADDR reaches U2 and R6.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADDR | R6.2, U2.4 (ADDR) |

## IRQ0 · Control contacts

IRQ reaches U2 and the indicator branch.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IRQ | D1.C, U2.1 (#IRQ) |

## JP10 · Touch electrode

ELEC6 reaches U2 and the matching clip.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC6 | AL7.P$1 (1), AL7.P$2 (1), U2.14 (ELE6/LED2) |

## JP11 · Touch electrode

ELEC5 reaches U2 and the matching clip.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC5 | AL6.P$1 (1), AL6.P$2 (1), U2.13 (ELE5/LED1) |

## JP12 · Touch electrode

ELEC4 reaches U2 and the matching clip.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC4 | AL5.P$1 (1), AL5.P$2 (1), U2.12 (ELE4/LED0) |

## JP13 · Touch electrode

ELEC3 reaches U2 and the matching clip.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC3 | AL4.P$1 (1), AL4.P$2 (1), U2.11 (ELE3) |

## JP14 · Touch electrode

ELEC2 reaches U2 and the matching clip.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC2 | AL3.P$1 (1), AL3.P$2 (1), U2.10 (ELE2) |

## JP15 · Touch electrode

ELEC1 reaches U2 and the matching clip.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC1 | AL2.P$1 (1), AL2.P$2 (1), U2.9 (ELE1) |

## JP16 · Touch electrode

ELEC0 reaches U2 and the matching clip.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC0 | AL1.P$1 (1), AL1.P$2 (1), U2.8 (ELE0) |

## JP2 · Touch electrode

ELEC11 reaches U2 and the matching clip.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC11 | AL12.P$1 (1), AL12.P$2 (1), U2.19 (ELE11/LED7) |

## JP3 · Touch electrode

ELEC10 reaches U2 and the matching clip.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC10 | AL11.P$1 (1), AL11.P$2 (1), U2.18 (ELE10/LED6) |

## JP5 · Touch electrode

ELEC9 reaches U2 and the matching clip.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC9 | AL10.P$1 (1), AL10.P$2 (1), U2.17 (ELE9/LED5) |

## JP7 · Touch electrode

ELEC8 reaches U2 and the matching clip.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC8 | AL9.P$1 (1), AL9.P$2 (1), U2.16 (ELE8/LED4) |

## JP9 · Touch electrode

ELEC7 reaches U2 and the matching clip.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC7 | AL8.P$1 (1), AL8.P$2 (1), U2.15 (ELE7/LED3) |

## JP8 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | U$41.A0 |
| 5 | A1 | U$41.A1 |
| 4 | A2 | U$41.A2 |
| 3 | A3 | U$41.A3 |
| 2 | A4 | U$41.A4 (A4/SDA) |
| 1 | A5 | U$41.A5 (A5/SCL) |

## JP1 · Digital I/O

D0–7 pass to the Arduino.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | U$41.D0 |
| 7 | D1 | U$41.D1 |
| 6 | D2 | U$41.D2 |
| 5 | D3 | U$41.D3 |
| 4 | D4 | U$41.D4 |
| 3 | D5 | U$41.D5 |
| 2 | D6 | U$41.D6 |
| 1 | D7 | U$41.D7 |

## JP4 · Power and control

VIN, +3V, +5V and RESET reach the host.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V | U$41.3V |
| 4 | +5V | C5.1, SJ1.1, U$41.5V, U4.1 (IN), U4.3 (EN) |
| 2 | GND | C2.2, C3.2, C4.2, C5.2, JP6.4, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND) and 3 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, C5.2, JP6.4, R5.1, R6.1, SW2.B (S), SW2.B' (S1), U$41.GND, U$41.GND@1 (GND), U$41.GND@2 (GND) and 3 more in the pin evidence |
| 8 | NC | U$41.RESERVED |
| 7 | VCCIO | R2.2, R4.2, SJ1.2, U$41.IOREF |
| 1 | VIN | U$41.VIN |
| 6 | !RESET | SW2.A (P), SW2.A' (P1), U$41.RESET (/RESET) |
