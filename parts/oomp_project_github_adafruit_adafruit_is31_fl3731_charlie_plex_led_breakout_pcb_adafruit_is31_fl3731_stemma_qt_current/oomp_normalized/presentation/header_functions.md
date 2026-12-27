# Adafruit IS31 FL3731 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Matrix B and I²C

CB1 to CB9 reach U1 alongside SDA, SCL, VCC and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CB1 | U1.7 (CB1) |
| 6 | CB2 | U1.8 (CB2) |
| 7 | CB3 | U1.9 (CB3) |
| 8 | CB4 | U1.10 (CB4) |
| 9 | CB5 | U1.11 (CB5) |
| 10 | CB6 | U1.12 (CB6) |
| 11 | CB7 | U1.13 (CB7) |
| 12 | CB8 | U1.14 (CB8) |
| 13 | CB9 | U1.15 (CB9) |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), JP5.2, R1.1 and 4 more in the pin evidence |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), JP5.3, R4.1, SJ2.2, U1.20 (SCL) |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), JP5.4, R3.1, SJ3.2, U1.19 (SDA) |
| 1 | VCC | C1.1, C4.1, C5.1, CONN1.2 (V+), CONN2.2 (V+), JP5.1, R2.1, R3.2, R4.2, R5.2, SJ1.2, U1.2 (VCC) |

## JP5 · Driver control and audio

SCL and SDA control U1. AUDIOIN couples through C3. INTB and SHUTDOWN have separate bias resistors.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AUDIOIN | C3.2, JP4.13 |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), JP2.2, R1.1 and 4 more in the pin evidence |
| 6 | INTB | JP4.11, R5.1, U1.4 (INTB) |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), JP2.3, R4.1, SJ2.2, U1.20 (SCL) |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), JP2.4, R3.1, SJ3.2, U1.19 (SDA) |
| 7 | SHUTDOWN | JP4.10, R2.2, U1.3 (SHUTDOWN) |
| 1 | VCC | C1.1, C4.1, C5.1, CONN1.2 (V+), CONN2.2 (V+), JP2.1, R2.1, R3.2, R4.2, R5.2, SJ1.2, U1.2 (VCC) |

## JP4 · Matrix A and audio

CA1 to CA9 reach U1 with ADDR, INTB and SHUTDOWN. AUDIOIN couples through C3.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | ADDR | R6.2, SJ1.1, SJ2.1, SJ3.1, U1.18 (ADDR) |
| 13 | AUDIOIN | C3.2, JP5.5 |
| 1 | CA1 | U1.21 (CA1) |
| 2 | CA2 | U1.22 (CA2) |
| 3 | CA3 | U1.23 (CA3) |
| 4 | CA4 | U1.24 (CA4) |
| 5 | CA5 | U1.25 (CA5) |
| 6 | CA6 | U1.26 (CA6) |
| 7 | CA7 | U1.27 (CA7) |
| 8 | CA8 | U1.28 (CA8) |
| 9 | CA9 | U1.1 (CA9) |
| 11 | INTB | JP5.6, R5.1, U1.4 (INTB) |
| 10 | SHUTDOWN | JP5.7, R2.2, U1.3 (SHUTDOWN) |
