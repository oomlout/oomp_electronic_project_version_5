# Spark Fun PWM Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino PWM control

SIN and SCLK feed the serial path alongside BLANK, GSCLK and XLAT.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| D10 | BLANK | JP9.3, R1.1, U3.31 (BLANK) |
| D8 | D8 | SJ2.3 |
| D12 | D12 | SJ1.1 |
| GND@0 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 16 more in the pin evidence |
| GND@1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 16 more in the pin evidence |
| GND@2 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 16 more in the pin evidence |
| D3 | GSCLK | JP9.1, U3.24 (GSCLK) |
| D13 | SCLK | JP9.5, U3.1 (SCLK) |
| D11 | SIN | U3.2 (SIN) |
| VIN | VIN | C1.A (+), JP19.1, JP20.2, JP21.2, S1.1 (O), U2.3 (IN) |
| D9 | XLAT | JP9.2, U3.32 (XLAT) |
| D5 | unconnected-(U1-*D5-PadD5) | — |
| D6 | unconnected-(U1-*D6-PadD6) | — |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| 5V | unconnected-(U1-Pad5V) | — |
| A0 | unconnected-(U1-PadA0) | — |
| A1 | unconnected-(U1-PadA1) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| A4 | unconnected-(U1-PadA4) | — |
| A5 | unconnected-(U1-PadA5) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D2 | unconnected-(U1-PadD2) | — |
| D4 | unconnected-(U1-PadD4) | — |
| D7 | unconnected-(U1-PadD7) | — |
| RES | unconnected-(U1-PadRES) | — |
| RX | unconnected-(U1-PadRX) | — |
| TX | unconnected-(U1-PadTX) | — |

## JP9 · Control contacts

SOUT, GSCLK, SCLK, XLAT and BLANK reach U3.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BLANK | R1.1, U1.D10 (*D10), U3.31 (BLANK) |
| 7 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 1 | GSCLK | U1.D3 (*D3), U3.24 (GSCLK) |
| 5 | SCLK | U1.D13, U3.1 (SCLK) |
| 4 | SOUT | U3.23 (SOUT) |
| 6 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP10.2, JP11.2 and 21 more in the pin evidence |
| 2 | XLAT | U1.D9 (*D9), U3.32 (XLAT) |

## J9 · PWM outputs

OUT9 reaches U3 and R15 alongside VCC and ground.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT9 | R15.1, U3.15 (OUT9) |
| 2 | VCC | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP0 · PWM outputs

OUT0 reaches U3 and R6 alongside VCC and ground.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT0 | R6.1, U3.4 (OUT0) |
| 2 | VCC | J9.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP1 · PWM outputs

OUT1 reaches U3 and R7 alongside VCC and ground.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT1 | R7.1, U3.5 (OUT1) |
| 2 | VCC | J9.2, JP0.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP10 · PWM outputs

OUT10 reaches U3 and R16 alongside VCC and ground.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT10 | R16.1, U3.16 (OUT10) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP11.2 and 21 more in the pin evidence |

## JP11 · PWM outputs

OUT11 reaches U3 and R17 alongside VCC and ground.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT11 | R17.1, U3.17 (OUT11) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2 and 21 more in the pin evidence |

## JP12 · PWM outputs

OUT12 reaches U3 and R18 alongside VCC and ground.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT12 | R18.1, U3.18 (OUT12) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2 and 21 more in the pin evidence |

## JP13 · PWM outputs

OUT13 reaches U3 and R19 alongside VCC and ground.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT13 | R19.1, U3.19 (OUT13) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2 and 21 more in the pin evidence |

## JP14 · PWM outputs

OUT14 reaches U3 and R20 alongside VCC and ground.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT14 | R20.1, U3.20 (OUT14) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2 and 21 more in the pin evidence |

## JP15 · PWM outputs

OUT15 reaches U3 and R21 alongside VCC and ground.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT15 | R21.1, U3.21 (OUT15) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2 and 21 more in the pin evidence |

## JP2 · PWM outputs

OUT2 reaches U3 and R8 alongside VCC and ground.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT2 | R8.1, U3.6 (OUT2) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP3 · PWM outputs

OUT3 reaches U3 and R9 alongside VCC and ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT3 | R9.1, U3.7 (OUT3) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP4 · PWM outputs

OUT4 reaches U3 and R10 alongside VCC and ground.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP5.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT4 | R10.1, U3.8 (OUT4) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP5 · PWM outputs

OUT5 reaches U3 and R11 alongside VCC and ground.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP6.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT5 | R11.1, U3.9 (OUT5) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP6.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP6 · PWM outputs

OUT6 reaches U3 and R12 alongside VCC and ground.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP7.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT6 | R12.1, U3.10 (OUT6) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP7.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP7 · PWM outputs

OUT7 reaches U3 and R13 alongside VCC and ground.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP8.1 and 18 more in the pin evidence |
| 3 | OUT7 | R13.1, U3.11 (OUT7) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP8.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP8 · PWM outputs

OUT8 reaches U3 and R14 alongside VCC and ground.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 3 | OUT8 | R14.1, U3.14 (OUT8) |
| 2 | VCC | J9.2, JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP9.6, JP10.2, JP11.2 and 21 more in the pin evidence |

## JP21 · Input supply

VIN reaches S1 with a ground contact.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, J9.1, JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1 and 18 more in the pin evidence |
| 2 | VIN | C1.A (+), JP19.1, JP20.2, S1.1 (O), U1.VIN, U2.3 (IN) |
