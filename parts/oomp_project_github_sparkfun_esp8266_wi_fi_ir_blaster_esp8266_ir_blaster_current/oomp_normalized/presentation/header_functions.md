# esp8266 ir blaster · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, DTR, GND, RXI, TXO · connects to U1 ESP-12S / C2 1.0uF

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C4.1, J2.3, R1.2, R2.1, R5.2, R6.2, R8.1, U1.8 (VCC), U2.3 (VS), U3.5 (OUT) |
| 1 | DTR | C2.2, D3.C |
| 6 | GND | C1.2, C3.2, C4.2, J2.1, Q1.2 (E), R3.1, R4.2, S1.1, S1.2 (1), S2.1, S2.2 (1), U1.9 (GND) and 3 more in the pin evidence |
| 3 | RXI | U1.15 (RXD0) |
| 2 | TXO | U1.16 (TXD0) |
| 5 | unconnected-(J1-CTS-Pad5) | — |

## J2 · Analog signals + Digital I/O

Exposes 3.3V, ADC, GND, IO2, IO5, IO12, IO14 and more · connects to U1 ESP-12S

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C4.1, J1.4 (VCC), R1.2, R2.1, R5.2, R6.2, R8.1, U1.8 (VCC), U2.3 (VS), U3.5 (OUT) |
| 7 | ADC | U1.2 (ADC) |
| 1 | GND | C1.2, C3.2, C4.2, J1.6 (GND), Q1.2 (E), R3.1, R4.2, S1.1, S1.2 (1), S2.1, S2.2 (1), U1.9 (GND) and 3 more in the pin evidence |
| 4 | IO2 | R1.1, U1.11 (IO2) |
| 8 | IO5 | D2.A, U1.14 (IO5) |
| 5 | IO12 | U1.6 (IO12) |
| 6 | IO14 | U1.5 (IO14) |
| 2 | VIN | C3.1, U3.1 (IN), U3.3 (EN) |
