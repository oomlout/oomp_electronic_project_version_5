# Red Bot · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP16 · Battery supply

GND to MOD1. V_BATT to U2.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 46 more in the pin evidence |
| 2 | V_BATT | D1.A, JP3.VIN0 (PWR), Q1.5 (D), Q1.6 (D), R11.2, U2.13 (VM2), U2.14 (VM3), U2.24 (VM1) |

## JP1 · Motor output

L01 to U2. L02 to U2.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | L01 | JP15.2, U2.1 (A01), U2.2 (A01) |
| 3 | L01 | JP15.2, U2.1 (A01), U2.2 (A01) |
| 2 | L02 | JP15.1, U2.5 (A02), U2.6 (A02) |

## JP2 · Motor output

R01 to U2. R02 to U2.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | R01 | JP14.2, U2.11 (B01), U2.12 (B01) |
| 3 | R01 | JP14.2, U2.11 (B01), U2.12 (B01) |
| 2 | R02 | JP14.1, U2.7 (B02), U2.8 (B02) |

## JP14 · Motor output

R01 to U2. R02 to U2.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | R01 | JP2.1, JP2.3, U2.11 (B01), U2.12 (B01) |
| 1 | R02 | JP2.2, U2.7 (B02), U2.8 (B02) |

## JP15 · Motor output

L01 to U2. L02 to U2.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | L01 | JP1.1, JP1.3, U2.1 (A01), U2.2 (A01) |
| 1 | L02 | JP1.2, U2.5 (A02), U2.6 (A02) |

## JP10 · Serial sensors

SENSOR_0/SW_TXO and SENSOR_1/SW_RXI reach U1. Check software serial selection.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 4 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 1 | SENSOR_0/SW_TXO | S3.3, U1.23 (PC0(ADC0)) |
| 2 | SENSOR_1/SW_RXI | S3.6, U1.24 (PC1(ADC1)) |

## JP11 · Sensor pairs

5V to U1. GND to MOD1. SENSOR_2 to U1. SENSOR_3 to U1.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 4 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 1 | SENSOR_2 | U1.25 (PC2(ADC2)) |
| 2 | SENSOR_3 | U1.26 (PC3(ADC3)) |

## JP12 · Sensor pairs

5V to U1. GND to MOD1. SENSOR_4 to U1. SENSOR_5 to U1.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 4 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 1 | SENSOR_4 | U1.27 (PC4(ADC4/SDA)) |
| 2 | SENSOR_5 | U1.28 (PC5(ADC5/SCL)) |

## JP13 · Sensor pairs

5V to U1. GND to MOD1. SENSOR_6 to U1. SENSOR_7 to U1.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 4 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3 and 21 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 1 | SENSOR_6 | U1.19 (ADC6) |
| 2 | SENSOR_7 | U1.22 (ADC7) |

## JP8 · Servo pairs

GND to MOD1. SERVO_1 to U1. SERVO_2 to U1. V_GATED to JP9.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 1 | SERVO_1 | U1.1 (PD3(INT1)) |
| 2 | SERVO_2 | U1.13 (PB1(OC1A)) |
| 3 | V_GATED | JP9.3, JP9.4, Q1.3 (S) |
| 4 | V_GATED | JP9.3, JP9.4, Q1.3 (S) |

## JP9 · Servo pairs

GND to MOD1. SERVO_3 to U1. SERVO_4/MOSI to U1. V_GATED to JP8.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 45 more in the pin evidence |
| 1 | SERVO_3 | U1.14 (PB2(SS/OC1B)) |
| 2 | SERVO_4/MOSI | JP5.4, U1.15 (PB3(MOSI/OC2)) |
| 3 | V_GATED | JP8.3, JP8.4, Q1.3 (S) |
| 4 | V_GATED | JP8.3, JP8.4, Q1.3 (S) |

## JP6 · 5V rails

Only 5V and GND are assigned.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP7.1, JP7.3, JP7.5, JP7.7, JP7.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 3 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP7.1, JP7.3, JP7.5, JP7.7, JP7.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 5 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP7.1, JP7.3, JP7.5, JP7.7, JP7.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 7 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP7.1, JP7.3, JP7.5, JP7.7, JP7.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 9 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP7.1, JP7.3, JP7.5, JP7.7, JP7.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 10 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 2 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 8 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |

## JP7 · 5V rails

Only 5V and GND are assigned.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 3 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 5 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 7 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 9 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP5.2, JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP10.3, JP10.4 and 18 more in the pin evidence |
| 10 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 2 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |
| 8 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 42 more in the pin evidence |

## JP5 · AVR programming

MISO, SCK and SERVO_4/MOSI reach U1. Check loading on JP9 before programming.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C2.1, C3.1, C4.1, C9.A (+), JP6.1, JP6.3, JP6.5, JP6.7, JP6.9, JP7.1, JP7.3, JP7.5 and 22 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 46 more in the pin evidence |
| 1 | MISO | U1.16 (PB4(MISO)) |
| 5 | RESET | C7.1, R1.2, S4.3, U1.29 (PC6(/RESET)) |
| 3 | SCK | R7.2, U1.17 (PB5(SCK)) |
| 4 | SERVO_4/MOSI | JP9.2, U1.15 (PB3(MOSI/OC2)) |

## MOD1 · XBee socket

XBEE_TXO and XBEE_RXI are radio serial. DIO3 reaches U6. Check the fitted radio and routing.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C8.A (+), U4.5 (OUT) |
| 10 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.C (-), C9.C (-), D4.C, D6.C, JP3.GND (GNDBREAK), JP3.P$4 (GND), JP4.GND and 46 more in the pin evidence |
| 17 | XBEE_DIO3 | R12.1, U6.2 (B) |
| 3 | XBEE_RXI | R4.1 |
| 2 | XBEE_TXO | S3.5 |
| 12 | unconnected-(MOD1-CTS-Pad12) | — |
| 20 | unconnected-(MOD1-DIO0-Pad20) | — |
| 19 | unconnected-(MOD1-DIO1-Pad19) | — |
| 18 | unconnected-(MOD1-DIO2-Pad18) | — |
| 11 | unconnected-(MOD1-DIO4-Pad11) | — |
| 15 | unconnected-(MOD1-DIO5-Pad15) | — |
| 13 | unconnected-(MOD1-DIO9-Pad13) | — |
| 7 | unconnected-(MOD1-DIO11-Pad7) | — |
| 4 | unconnected-(MOD1-DIO12-Pad4) | — |
| 9 | unconnected-(MOD1-DTR-Pad9) | — |
| 8 | unconnected-(MOD1-RES-Pad8) | — |
| 14 | unconnected-(MOD1-RES-Pad14) | — |
| 5 | unconnected-(MOD1-RESET-Pad5) | — |
| 6 | unconnected-(MOD1-RSSI-Pad6) | — |
| 16 | unconnected-(MOD1-RTS-Pad16) | — |
