# Adafruit Proto Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## M1 · Arduino prototyping rows

Analog and digital positions fan out to prototyping contacts alongside power and ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C1.1, C2.1, JP1.4, U$24.P$3 (P$1), VCCSTRIP1.P$1, VCCSTRIP2.P$1 |
| 3V | 3.3V | JP1.5 |
| GND | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, JP1.2, JP1.3, LED1.K (C), LED2.K (C), RESET0.1 (S), RESET0.2 (S1), S1.3 (P), S1.4 (P1) and 2 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, JP1.2, JP1.3, LED1.K (C), LED2.K (C), RESET0.1 (S), RESET0.2 (S1), S1.3 (P), S1.4 (P1) and 2 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, JP1.2, JP1.3, LED1.K (C), LED2.K (C), RESET0.1 (S), RESET0.2 (S1), S1.3 (P), S1.4 (P1) and 2 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, JP1.2, JP1.3, LED1.K (C), LED2.K (C), RESET0.1 (S), RESET0.2 (S1), S1.3 (P), S1.4 (P1) and 2 more in the pin evidence |
| VIN | N$153 | JP1.1 |
| IOREF | N$15 | JP1.7 |
| D0 | N$93 | JP4.1 |
| D1 | N$94 | JP4.2 |
| D2 | N$115 | JP4.3 |
| D3 | N$116 | JP4.4 |
| D4 | N$117 | JP4.5 |
| D5 | N$135 | JP4.6 |
| D6 | N$145 | JP4.7 |
| D7 | N$152 | JP4.8 |
| A0 | N$58 | JP9.1 |
| A1 | N$59 | JP9.2 |
| A2 | N$70 | JP9.3 |
| A3 | N$88 | JP9.4 |
| A4 | N$89 | JP9.5 |
| A5 | N$92 | JP9.6 |
| AREF | N$2 | U$1.3 |
| D8 | N$57 | U$1.10 |
| D9 | N$56 | U$1.9 |
| D10 | N$55 | U$1.8 |
| D11 | N$54 | U$1.7 |
| D12 | N$45 | U$1.6 |
| D13 | N$5 | U$1.5 |
| SCL | N$154 | U$1.1 |
| SDA | N$164 | U$1.2 |
| RESET | RESET | JP1.6, RESET0.3 (P), RESET0.4 (P1) |
| RESET_ICSP | RESET | JP1.6, RESET0.3 (P), RESET0.4 (P1) |
| 5V_ICSP | unconnected-(M1-5V-Pad5V_ICSP) | — |
| MISO | unconnected-(M1-PadMISO) | — |
| MOSI | unconnected-(M1-PadMOSI) | — |
| RESERVED | N$4 | JP1.8 |
| SCK | unconnected-(M1-PadSCK) | — |

## U$1 · Digital I/O

Host digital row. Check individual D pins against M1.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, JP1.2, JP1.3, LED1.K (C), LED2.K (C), M1.GND, M1.GND@1 (GND), M1.GND@2 (GND), M1.GND@3 (GND) and 5 more in the pin evidence |
| 3 | N$2 | M1.AREF |
| 10 | N$57 | M1.D8 |
| 9 | N$56 | M1.D9 |
| 8 | N$55 | M1.D10 |
| 7 | N$54 | M1.D11 |
| 6 | N$45 | M1.D12 |
| 5 | N$5 | M1.D13 |
| 1 | N$154 | M1.SCL |
| 2 | N$164 | M1.SDA |

## JP9 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$58 | M1.A0 |
| 2 | N$59 | M1.A1 |
| 3 | N$70 | M1.A2 |
| 4 | N$88 | M1.A3 |
| 5 | N$89 | M1.A4 (A4/SDA) |
| 6 | N$92 | M1.A5 (A5/SCL) |

## JP1 · Power and control

Host rails, reset and the reserved contact reach M1.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C1.1, C2.1, M1.5V, U$24.P$3 (P$1), VCCSTRIP1.P$1, VCCSTRIP2.P$1 |
| 5 | 3.3V | M1.3V |
| 2 | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, LED1.K (C), LED2.K (C), M1.GND, M1.GND@1 (GND), M1.GND@2 (GND), M1.GND@3 (GND), RESET0.1 (S), RESET0.2 (S1) and 4 more in the pin evidence |
| 3 | GND | C1.2, C2.2, GNDSTRIP1.P$1, GNDSTRIP2.P$1, LED1.K (C), LED2.K (C), M1.GND, M1.GND@1 (GND), M1.GND@2 (GND), M1.GND@3 (GND), RESET0.1 (S), RESET0.2 (S1) and 4 more in the pin evidence |
| 1 | N$153 | M1.VIN |
| 7 | N$15 | M1.IOREF |
| 6 | RESET | M1.RESET (/RESET), M1.RESET_ICSP (RST), RESET0.3 (P), RESET0.4 (P1) |
| 8 | N$4 | M1.RESERVED |

## JP4 · Digital I/O

Host digital row. Check individual D pins against M1.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$93 | M1.D0 |
| 2 | N$94 | M1.D1 |
| 3 | N$115 | M1.D2 |
| 4 | N$116 | M1.D3 |
| 5 | N$117 | M1.D4 |
| 6 | N$135 | M1.D5 |
| 7 | N$145 | M1.D6 |
| 8 | N$152 | M1.D7 |
