# Adafruit SIM808 Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm IC1 VHCT versus ABT logic family.

## JP3 · Buzzer

BUZZ- to D3. VBAT to U2.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BUZZ- | D3.A, Q1.C |
| 2 | VBAT | C5.1, C6.1, C7.1, CN2.2, D1.C, D3.C, D8.A, U2.3 (VBAT), U3.P$4 (VBAT), U3.P$5 (VBAT), U3.P$6 (VBAT) |

## JP4 · GPIO access

D8 to D13 and adjacent host contacts extend M1. Check labels and ground.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2) and 47 more in the pin evidence |
| 1 | SCL | M1.SCL |
| 2 | SDA | M1.SDA |
| 3 | AREF | M1.AREF |
| 5 | D13 | M1.D13 |
| 6 | D12 | M1.D12 |
| 7 | D11 | M1.D11 |
| 8 | D10 | M1.D10 |
| 9 | D9 | M1.D9 |
| 10 | D8 | M1.D8 |

## JP1 · Speaker pair

SPEAKER1+ to U3. SPEAKER1- to U3.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SPEAKER1+ | C11.2, C16.1, C16.2 (1), C17.1, C17.2 (1), U3.P$21 (SPK1P) |
| 2 | SPEAKER1- | C16.3 (1), C16.4 (1), C16.6 (2), C16.7 (2), C17.3 (1), C17.5 (2), C17.6 (2), C17.7 (2), U3.P$22 (SPK1N) |

## JP2 · Microphone pair

MIC1+ to U3. MIC1- to U3.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MIC1+ | C14.1, C14.2 (1), C15.1, C15.2 (1), U3.P$19 (MIC1P), X4.1-GND (TIP) |
| 2 | MIC1- | C14.3 (1), C14.4 (1), C14.6 (2), C14.7 (2), C15.3 (1), C15.5 (2), C15.6 (2), C15.7 (2), U3.P$20 (MIC1N) |

## JP7 · Analog fanout

Analog contacts parallel M1. A4/SDA and A5/SCL are host labels only.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A3 | M1.A3 |
| 4 | A2 | M1.A2 |
| 5 | A1 | M1.A1 |
| 6 | A0 | M1.A0 |
| 2 | A4 | M1.A4 (A4/SDA) |
| 1 | A5 | M1.A5 (A5/SCL) |

## JP10 · Modem serial

RXD_5V and TXD_5V join RTS, RI, reset, power and network status. Verify translation before use.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | NETSTAT_5V | IC1.11 (O), R5.2 |
| 8 | PWRKEY_5V | D5.C, SJ6.2 |
| 7 | PWRSTAT_5V | IC1.8 (O), R4.2 |
| 3 | RESET_5V | D6.C, SJ4.2 |
| 5 | RI_5V | IC1.6 (O) |
| 4 | RTS_5V | D7.C, SJ5.2 |
| 1 | RXD_5V | D4.C, SJ2.2 |
| 2 | TXD_5V | IC1.3 (O), SJ3.2 |

## JP5 · GPIO access

D2 through D5 share the routing options. Check enabled links before use.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | M1.D2, SJ2.1 |
| 5 | D3 | M1.D3, SJ3.1 |
| 4 | D4 | M1.D4, SJ4.1 |
| 3 | D5 | M1.D5, SJ5.1 |
| 1 | D7 | M1.D7 |
| 2 | D6 | M1.D6 |
| 7 | D1 | M1.D1 |
| 8 | D0 | M1.D0 |

## JP6 · Arduino power

Supplies and reset reach M1. Contact 8 shares the reserved pad.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V3 | C2.1, L2.2, M1.3V, SJ1.3 |
| 4 | 5V | M1.5V, SJ1.1, SW2.P1, SW2.P2 |
| 2 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2) and 46 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2) and 46 more in the pin evidence |
| 1 | VIN | M1.VIN |
| 7 | IOREF | M1.IOREF |
| 6 | RST | M1.RESET (/RESET), SW1.B (S), SW1.B' (S1) |
| 8 | NC | M1.RESERVED |

## DTR0 · DTR contact

DTR_5V to D9.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR_5V | D9.C |

## PPS0 · GPS timing

GPS_PPS to U3.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPS_PPS | U3.P$37 (1PPS) |

## PWM0 · PWM contact

PWM1 to U3.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWM1 | Q1.B, U3.P$42 (PWM1) |

## M1 · Arduino host

D2 to D5 serve configurable modem paths. A4/SDA and A5/SCL are extensions only. Verify links to JP10.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | +3V3 | C2.1, JP6.5, L2.2, SJ1.3 |
| 5V | 5V | JP6.4, SJ1.1, SW2.P1, SW2.P2 |
| D2 | D2 | JP5.6, SJ2.1 |
| D3 | D3 | JP5.5, SJ3.1 |
| D4 | D4 | JP5.4, SJ4.1 |
| D5 | D5 | JP5.3, SJ5.1 |
| GND | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2) and 45 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2) and 45 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2) and 45 more in the pin evidence |
| SCL | SCL | JP4.1 |
| SDA | SDA | JP4.2 |
| AREF | AREF | JP4.3 |
| D13 | D13 | JP4.5 |
| D12 | D12 | JP4.6 |
| D11 | D11 | JP4.7 |
| D10 | D10 | JP4.8 |
| D9 | D9 | JP4.9 |
| D8 | D8 | JP4.10 |
| D7 | D7 | JP5.1 |
| D6 | D6 | JP5.2 |
| D1 | D1 | JP5.7 |
| D0 | D0 | JP5.8 |
| VIN | VIN | JP6.1 |
| IOREF | IOREF | JP6.7 |
| A3 | A3 | JP7.3 |
| A2 | A2 | JP7.4 |
| A1 | A1 | JP7.5 |
| A0 | A0 | JP7.6 |
| A4 | A4 | JP7.2 |
| A5 | A5 | JP7.1 |
| RESET | RST | JP6.6, SW1.B (S), SW1.B' (S1) |
| 5V_ICSP | unconnected-(M1-5V-Pad5V_ICSP) | — |
| GND@2 | unconnected-(M1-GND-PadGND@2) | — |
| MISO | unconnected-(M1-PadMISO) | — |
| MOSI | unconnected-(M1-PadMOSI) | — |
| RESERVED | NC | JP6.8 |
| SCK | unconnected-(M1-PadSCK) | — |
| RESET_ICSP | unconnected-(M1-RST-PadRESET_ICSP) | — |
