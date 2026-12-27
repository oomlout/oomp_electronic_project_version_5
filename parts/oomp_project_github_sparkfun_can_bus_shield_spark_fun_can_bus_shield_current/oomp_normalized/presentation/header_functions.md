# Spark Fun CAN Bus Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino R3 host

SPI selects U4 or the card. UART or D4/5 can route to the GPS socket via SJ1/2. Also reaches joystick, LEDs, LCD, A0, reset and rails.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | C8.2, C9.1, U1.4 (VCC), U6.1 (VCC) |
| 5V | 5V | C1.2, C6.2, JP5.1, U4.18 (VDD), U5.3 (VDD), D4.A, JP1.1, U3.2 |
| VIN | 12V | C4.1, D1.C |
| A0 | A0 | — |
| AREF | AREF | — |
| D10 | CAN_CS | U4.16 (CS) |
| D2 | CAN_INT | U4.12 (INT) |
| D3 | D3 | — |
| D4 | D4 | SJ2.3 |
| D5 | D5 | SJ1.3 |
| GND@0 | GND | C1.1, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, D5.3, JP5.2, R13.1, SJ5.2, U4.9 (VSS) and 17 more in the pin evidence |
| GND@1 | GND | C1.1, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, D5.3, JP5.2, R13.1, SJ5.2, U4.9 (VSS) and 17 more in the pin evidence |
| GND@2 | GND | C1.1, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, D5.3, JP5.2, R13.1, SJ5.2, U4.9 (VSS) and 17 more in the pin evidence |
| A4 | JOY-CLICK | U7.CTR (CENT) |
| A3 | JOY-DOWN | U7.D (DOWN) |
| A2 | JOY-LEFT | U7.C (LEFT) |
| A5 | JOY-RIGHT | U7.B (RIGHT) |
| A1 | JOY-UP | U7.A (UP) |
| D6 | LCD | JP1.3 |
| D8 | LED1 | D2.A |
| D7 | LED2 | D3.A |
| D12 | MISO | U4.15 (SO), U1.7 (DO) |
| D11 | MOSI | U4.14 (SI), U6.5 (2A) |
| RES | RS | U4.17 (RESET), S2.3 (2) |
| RX | RX | SJ2.1 |
| D13 | SCK | U4.13 (SCK), U6.7 (3A) |
| D9 | SD_CS | U6.3 (1A) |
| TX | TX | SJ1.1 |
| IOREF | unconnected-(U2-PadIOREF) | — |
| SCL | unconnected-(U2-PadSCL) | — |
| SDA | unconnected-(U2-PadSDA) | — |

## JP1 · LCD option

DNP polarized row for U2 D6 labelled LCD with 5V and ground. Protocol unspecified.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.2, C6.2, JP5.1, U4.18 (VDD), U5.3 (VDD), D4.A, U2.5V, U3.2 |
| 2 | GND | C1.1, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, D5.3, JP5.2, R13.1, SJ5.2, U4.9 (VSS) and 19 more in the pin evidence |
| 3 | LCD | U2.D6 (*D6) |

## JP5 · CAN access

DNP breakout of U5 CANH and CANL with 5V and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.2, C6.2, U4.18 (VDD), U5.3 (VDD), D4.A, JP1.1, U2.5V, U3.2 |
| 3 | CANH | D5.1, R12.2, SJ4.2, U5.7 (CANH) |
| 4 | CANL | D5.2, R10.2, SJ6.2, U5.6 (CANL) |
| 2 | GND | C1.1, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, D5.3, R13.1, SJ5.2, U4.9 (VSS), U5.2 (VSS) and 19 more in the pin evidence |
