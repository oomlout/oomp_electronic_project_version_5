# Micro ATX · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · Front panel audio

MIC and PWR_MIC expose the microphone connection. AUD_R and AUD_L carry the stereo channels.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J10.1, J11.1, J15.1, J17.1, J2.3, J2.5 and 47 more in the pin evidence |
| 1 | /MIC | — |
| 2 | /PWR_MIC | — |
| 3 | /AUD_R | — |
| 5 | /AUD_L | — |

## J10 · SPI and analog expansion

SCK, MISO, MOSI and SS share the row with A0 through A5 and three supply rails.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J11.1, J15.1, J17.1, J2.3, J2.5 and 47 more in the pin evidence |
| 14 | 3.3V | B1.3.3V, J11.14, J15.14, J17.14, J2.1 |
| 13 | 5V | B1.5V, J11.13, J15.13, J17.13, J2.4, J4.1, J4.2, J5.2, J6.2, M1.14, M1.24, M1.34 and 24 more in the pin evidence |
| 12 | 12V | B1.VIN, J11.12, J15.12, J17.12, J2.10 |
| 9 | /MISO | J11.9, J15.9, J17.9, J5.1, J6.1, M1.11 |
| 10 | /SCK | J11.10, J15.10, J17.10, J5.3, J6.3, M1.9 |
| 8 | /MOSI | J11.8, J15.8, J17.8, J5.4, J6.4, M1.10 |
| 2 | /A5 | B1.A5, J11.2, J15.2, J17.2, M1.41 |
| 3 | /A4 | B1.A4, J11.3, J15.3, J17.3, M1.40 |
| 4 | /A3 | B1.A3, J11.4, J15.4, J17.4, M1.39 |
| 5 | /A2 | B1.A2, J11.5, J15.5, J17.5, M1.38 |
| 6 | /A1 | B1.A1, J11.6, J15.6, J17.6, M1.37 |
| 7 | /A0 | B1.A0, J11.7, J15.7, J17.7, M1.36 |
| 11 | /SS | J11.11, J15.11, J17.11, M1.8 |

## J11 · SPI and analog expansion

SCK, MISO, MOSI and SS share the row with A0 through A5 and three supply rails.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J15.1, J17.1, J2.3, J2.5 and 47 more in the pin evidence |
| 14 | 3.3V | B1.3.3V, J10.14, J15.14, J17.14, J2.1 |
| 13 | 5V | B1.5V, J10.13, J15.13, J17.13, J2.4, J4.1, J4.2, J5.2, J6.2, M1.14, M1.24, M1.34 and 24 more in the pin evidence |
| 12 | 12V | B1.VIN, J10.12, J15.12, J17.12, J2.10 |
| 9 | /MISO | J10.9, J15.9, J17.9, J5.1, J6.1, M1.11 |
| 10 | /SCK | J10.10, J15.10, J17.10, J5.3, J6.3, M1.9 |
| 8 | /MOSI | J10.8, J15.8, J17.8, J5.4, J6.4, M1.10 |
| 2 | /A5 | B1.A5, J10.2, J15.2, J17.2, M1.41 |
| 3 | /A4 | B1.A4, J10.3, J15.3, J17.3, M1.40 |
| 4 | /A3 | B1.A3, J10.4, J15.4, J17.4, M1.39 |
| 5 | /A2 | B1.A2, J10.5, J15.5, J17.5, M1.38 |
| 6 | /A1 | B1.A1, J10.6, J15.6, J17.6, M1.37 |
| 7 | /A0 | B1.A0, J10.7, J15.7, J17.7, M1.36 |
| 11 | /SS | J10.11, J15.11, J17.11, M1.8 |

## J12 · Digital I/O

Connect external digital inputs or outputs · Exposes /D0, /D1, /D2, /D3, /D4, /D5, /D6 and more · connects to B1 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK / M1 ATMEGA32U4TQFP-44

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /D0 | B1.RX, J14.1, J7.1, J8.1, M1.20 |
| 2 | /D1 | B1.TX, J14.2, J7.2, J8.2, M1.21 |
| 3 | /D2 | B1.D2, B1.SDA, J14.3, J7.3, J8.3, M1.19, R5.2, U1.5, U2.5, U3.5, U4.5, U5.5 and 3 more in the pin evidence |
| 4 | /D3 | B1.D3, B1.SCL, J14.4, J7.4, J8.4, M1.18, R4.2, U1.6, U2.6, U3.6, U4.6, U5.6 and 3 more in the pin evidence |
| 5 | /D4 | B1.D4, J14.5, J7.5, J8.5, M1.25 |
| 6 | /D5 | B1.D5, J14.6, J7.6, J8.6, M1.31 |
| 7 | /D6 | B1.D6, J14.7, J7.7, J8.7, M1.27 |
| 8 | /D7 | B1.D7, J14.8, J7.8, J8.8, M1.1 |
| 9 | /D8 | B1.D8, J14.9, J7.9, J8.9, M1.28 |
| 10 | /D9 | B1.D9, J14.10, J7.10, J8.10, M1.29 |
| 11 | /D10 | B1.D10, J14.11, J7.11, J8.11, M1.30 |
| 12 | /D11 | B1.D11, J14.12, J7.12, J8.12, M1.12 |
| 13 | /D12 | B1.D12, J14.13, J7.13, J8.13, M1.26 |
| 14 | /D13 | B1.D13, J14.14, J7.14, J8.14, M1.32 |

## J14 · Digital I/O

Connect external digital inputs or outputs · Exposes /D0, /D1, /D2, /D3, /D4, /D5, /D6 and more · connects to B1 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK / M1 ATMEGA32U4TQFP-44

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /D0 | B1.RX, J12.1, J7.1, J8.1, M1.20 |
| 2 | /D1 | B1.TX, J12.2, J7.2, J8.2, M1.21 |
| 3 | /D2 | B1.D2, B1.SDA, J12.3, J7.3, J8.3, M1.19, R5.2, U1.5, U2.5, U3.5, U4.5, U5.5 and 3 more in the pin evidence |
| 4 | /D3 | B1.D3, B1.SCL, J12.4, J7.4, J8.4, M1.18, R4.2, U1.6, U2.6, U3.6, U4.6, U5.6 and 3 more in the pin evidence |
| 5 | /D4 | B1.D4, J12.5, J7.5, J8.5, M1.25 |
| 6 | /D5 | B1.D5, J12.6, J7.6, J8.6, M1.31 |
| 7 | /D6 | B1.D6, J12.7, J7.7, J8.7, M1.27 |
| 8 | /D7 | B1.D7, J12.8, J7.8, J8.8, M1.1 |
| 9 | /D8 | B1.D8, J12.9, J7.9, J8.9, M1.28 |
| 10 | /D9 | B1.D9, J12.10, J7.10, J8.10, M1.29 |
| 11 | /D10 | B1.D10, J12.11, J7.11, J8.11, M1.30 |
| 12 | /D11 | B1.D11, J12.12, J7.12, J8.12, M1.12 |
| 13 | /D12 | B1.D12, J12.13, J7.13, J8.13, M1.26 |
| 14 | /D13 | B1.D13, J12.14, J7.14, J8.14, M1.32 |

## J15 · SPI and analog expansion

SCK, MISO, MOSI and SS share the row with A0 through A5 and three supply rails.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J17.1, J2.3, J2.5 and 47 more in the pin evidence |
| 14 | 3.3V | B1.3.3V, J10.14, J11.14, J17.14, J2.1 |
| 13 | 5V | B1.5V, J10.13, J11.13, J17.13, J2.4, J4.1, J4.2, J5.2, J6.2, M1.14, M1.24, M1.34 and 24 more in the pin evidence |
| 12 | 12V | B1.VIN, J10.12, J11.12, J17.12, J2.10 |
| 9 | /MISO | J10.9, J11.9, J17.9, J5.1, J6.1, M1.11 |
| 10 | /SCK | J10.10, J11.10, J17.10, J5.3, J6.3, M1.9 |
| 8 | /MOSI | J10.8, J11.8, J17.8, J5.4, J6.4, M1.10 |
| 2 | /A5 | B1.A5, J10.2, J11.2, J17.2, M1.41 |
| 3 | /A4 | B1.A4, J10.3, J11.3, J17.3, M1.40 |
| 4 | /A3 | B1.A3, J10.4, J11.4, J17.4, M1.39 |
| 5 | /A2 | B1.A2, J10.5, J11.5, J17.5, M1.38 |
| 6 | /A1 | B1.A1, J10.6, J11.6, J17.6, M1.37 |
| 7 | /A0 | B1.A0, J10.7, J11.7, J17.7, M1.36 |
| 11 | /SS | J10.11, J11.11, J17.11, M1.8 |

## J17 · SPI and analog expansion

SCK, MISO, MOSI and SS share the row with A0 through A5 and three supply rails.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J2.3, J2.5 and 47 more in the pin evidence |
| 14 | 3.3V | B1.3.3V, J10.14, J11.14, J15.14, J2.1 |
| 13 | 5V | B1.5V, J10.13, J11.13, J15.13, J2.4, J4.1, J4.2, J5.2, J6.2, M1.14, M1.24, M1.34 and 24 more in the pin evidence |
| 12 | 12V | B1.VIN, J10.12, J11.12, J15.12, J2.10 |
| 9 | /MISO | J10.9, J11.9, J15.9, J5.1, J6.1, M1.11 |
| 10 | /SCK | J10.10, J11.10, J15.10, J5.3, J6.3, M1.9 |
| 8 | /MOSI | J10.8, J11.8, J15.8, J5.4, J6.4, M1.10 |
| 2 | /A5 | B1.A5, J10.2, J11.2, J15.2, M1.41 |
| 3 | /A4 | B1.A4, J10.3, J11.3, J15.3, M1.40 |
| 4 | /A3 | B1.A3, J10.4, J11.4, J15.4, M1.39 |
| 5 | /A2 | B1.A2, J10.5, J11.5, J15.5, M1.38 |
| 6 | /A1 | B1.A1, J10.6, J11.6, J15.6, M1.37 |
| 7 | /A0 | B1.A0, J10.7, J11.7, J15.7, M1.36 |
| 11 | /SS | J10.11, J11.11, J15.11, M1.8 |

## J3 · ATX supply control

PWR_OK, STDBY and PS_ON expose supply status, standby and power control alongside GND.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 45 more in the pin evidence |
| 3 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 45 more in the pin evidence |
| 5 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 45 more in the pin evidence |
| 4 | /PWR_OK | J2.8 |
| 6 | /STDBY | J2.9 |
| 2 | /PS_ON | J2.16 |

## J4 · USB data

Access the USB data pair · Exposes GND, 5V, /USB-, /USB+

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 46 more in the pin evidence |
| 8 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 46 more in the pin evidence |
| 1 | 5V | B1.5V, J10.13, J11.13, J15.13, J17.13, J2.4, J5.2, J6.2, M1.14, M1.24, M1.34, M1.44 and 23 more in the pin evidence |
| 2 | 5V | B1.5V, J10.13, J11.13, J15.13, J17.13, J2.4, J5.2, J6.2, M1.14, M1.24, M1.34, M1.44 and 23 more in the pin evidence |
| 3 | /USB- | — |
| 4 | /USB- | — |
| 5 | /USB+ | — |
| 6 | /USB+ | — |

## J5 · SPI programming pins

MISO, MOSI, SCK and RESET appear with supply and ground in a six-contact programming layout.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 47 more in the pin evidence |
| 2 | 5V | B1.5V, J10.13, J11.13, J15.13, J17.13, J2.4, J4.1, J4.2, J6.2, M1.14, M1.24, M1.34 and 24 more in the pin evidence |
| 1 | /MISO | J10.9, J11.9, J15.9, J17.9, J6.1, M1.11 |
| 3 | /SCK | J10.10, J11.10, J15.10, J17.10, J6.3, M1.9 |
| 4 | /MOSI | J10.8, J11.8, J15.8, J17.8, J6.4, M1.10 |
| 5 | /RESET | B1.RES, J6.5, M1.13, R3.2 |

## J6 · SPI programming pins

MISO, MOSI, SCK and RESET appear with supply and ground in a six-contact programming layout.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | B1.GND@, C10.2, C6.2, C7.2, C8.2, C9.2, J1.4, J10.1, J11.1, J15.1, J17.1, J2.3 and 47 more in the pin evidence |
| 2 | 5V | B1.5V, J10.13, J11.13, J15.13, J17.13, J2.4, J4.1, J4.2, J5.2, M1.14, M1.24, M1.34 and 24 more in the pin evidence |
| 1 | /MISO | J10.9, J11.9, J15.9, J17.9, J5.1, M1.11 |
| 3 | /SCK | J10.10, J11.10, J15.10, J17.10, J5.3, M1.9 |
| 4 | /MOSI | J10.8, J11.8, J15.8, J17.8, J5.4, M1.10 |
| 5 | /RESET | B1.RES, J5.5, M1.13, R3.2 |

## J7 · Digital I/O

Connect external digital inputs or outputs · Exposes /D0, /D1, /D2, /D3, /D4, /D5, /D6 and more · connects to B1 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK / M1 ATMEGA32U4TQFP-44

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /D0 | B1.RX, J12.1, J14.1, J8.1, M1.20 |
| 2 | /D1 | B1.TX, J12.2, J14.2, J8.2, M1.21 |
| 3 | /D2 | B1.D2, B1.SDA, J12.3, J14.3, J8.3, M1.19, R5.2, U1.5, U2.5, U3.5, U4.5, U5.5 and 3 more in the pin evidence |
| 4 | /D3 | B1.D3, B1.SCL, J12.4, J14.4, J8.4, M1.18, R4.2, U1.6, U2.6, U3.6, U4.6, U5.6 and 3 more in the pin evidence |
| 5 | /D4 | B1.D4, J12.5, J14.5, J8.5, M1.25 |
| 6 | /D5 | B1.D5, J12.6, J14.6, J8.6, M1.31 |
| 7 | /D6 | B1.D6, J12.7, J14.7, J8.7, M1.27 |
| 8 | /D7 | B1.D7, J12.8, J14.8, J8.8, M1.1 |
| 9 | /D8 | B1.D8, J12.9, J14.9, J8.9, M1.28 |
| 10 | /D9 | B1.D9, J12.10, J14.10, J8.10, M1.29 |
| 11 | /D10 | B1.D10, J12.11, J14.11, J8.11, M1.30 |
| 12 | /D11 | B1.D11, J12.12, J14.12, J8.12, M1.12 |
| 13 | /D12 | B1.D12, J12.13, J14.13, J8.13, M1.26 |
| 14 | /D13 | B1.D13, J12.14, J14.14, J8.14, M1.32 |

## J8 · Digital I/O

Connect external digital inputs or outputs · Exposes /D0, /D1, /D2, /D3, /D4, /D5, /D6 and more · connects to B1 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK / M1 ATMEGA32U4TQFP-44

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /D0 | B1.RX, J12.1, J14.1, J7.1, M1.20 |
| 2 | /D1 | B1.TX, J12.2, J14.2, J7.2, M1.21 |
| 3 | /D2 | B1.D2, B1.SDA, J12.3, J14.3, J7.3, M1.19, R5.2, U1.5, U2.5, U3.5, U4.5, U5.5 and 3 more in the pin evidence |
| 4 | /D3 | B1.D3, B1.SCL, J12.4, J14.4, J7.4, M1.18, R4.2, U1.6, U2.6, U3.6, U4.6, U5.6 and 3 more in the pin evidence |
| 5 | /D4 | B1.D4, J12.5, J14.5, J7.5, M1.25 |
| 6 | /D5 | B1.D5, J12.6, J14.6, J7.6, M1.31 |
| 7 | /D6 | B1.D6, J12.7, J14.7, J7.7, M1.27 |
| 8 | /D7 | B1.D7, J12.8, J14.8, J7.8, M1.1 |
| 9 | /D8 | B1.D8, J12.9, J14.9, J7.9, M1.28 |
| 10 | /D9 | B1.D9, J12.10, J14.10, J7.10, M1.29 |
| 11 | /D10 | B1.D10, J12.11, J14.11, J7.11, M1.30 |
| 12 | /D11 | B1.D11, J12.12, J14.12, J7.12, M1.12 |
| 13 | /D12 | B1.D12, J12.13, J14.13, J7.13, M1.26 |
| 14 | /D13 | B1.D13, J12.14, J14.14, J7.14, M1.32 |
