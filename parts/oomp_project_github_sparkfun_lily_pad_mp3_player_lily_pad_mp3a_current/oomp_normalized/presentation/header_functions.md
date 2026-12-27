# Lily Pad MP3a · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · FTDI access

VIN feeds U2. FTDI-DTR uses R20/R21 before C4 to RST. RXI uses R22 to TRIG5. TXO shares TRIG4 and optional SJ3.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | FTDI-DTR | R20.2 |
| 3 | FTDI-RXI | R22.2 |
| 5 | GND | C1.2, C2.C (-), C3.2, C5.C (-), C6.2, C7.C (-), C8.2, C9.2, C10.2, C17.2, C24.2, C25.2 and 57 more in the pin evidence |
| 6 | GND | C1.2, C2.C (-), C3.2, C5.C (-), C6.2, C7.C (-), C8.2, C9.2, C10.2, C17.2, C24.2, C25.2 and 57 more in the pin evidence |
| 2 | TRIG4/TXO | SJ3.2, U1.31 (PD1(TXD)), ST3.1, TP4.1 |
| 4 | VIN | C9.1, LED2.A, U2.4 (VIN), ST10.1, TP11.1 |

## JP3 · Battery power

VBATT reaches U2, S1 and the battery socket. Other contact is ground.

[Highlight B51](functional_blocks.html#B51) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.C (-), C3.2, C5.C (-), C6.2, C7.C (-), C8.2, C9.2, C10.2, C17.2, C24.2, C25.2 and 58 more in the pin evidence |
| 2 | VBATT | C10.1, JP1.2, S1.1 (3), U2.3 (VBAT) |

## JP4 · AVR programming

MISO, MOSI and SCK plus reset, 3.3V and ground reach ATMEGA328 U1 for in-system programming.

[Highlight B61](functional_blocks.html#B61) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C5.A (+), C6.1, D1.A, R3.2, R8.2, R18.1, R19.1, S1.4 (6), S2.5 (+), U1.18 (AVCC) and 19 more in the pin evidence |
| 6 | GND | C1.2, C2.C (-), C3.2, C5.C (-), C6.2, C7.C (-), C8.2, C9.2, C10.2, C17.2, C24.2, C25.2 and 58 more in the pin evidence |
| 1 | MISO | U1.16 (PB4(MISO)), U4.30 (S0), U7.7 (DO) |
| 4 | MOSI | U1.15 (PB3(MOSI/OC2)), U4.29 (SI), U7.3 (DI) |
| 5 | RST | C4.2, R3.1, U1.29 (PC6(/RESET)) |
| 3 | SCK | U1.17 (PB5(SCK)), U4.28 (SCLK), U7.5 (SCK) |
