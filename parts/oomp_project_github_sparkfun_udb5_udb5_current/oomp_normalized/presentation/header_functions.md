# UDB5 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm GPS population. D2523T U6 and EM406 U9 share GPS_RX and GPS_TX but use different supplies and pad assignments.

## JP12 · Analog channels

AN15 through AN18 join U1. A ground pin provides the return.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AN15 | U1.44 (RB15/AN15) |
| 4 | AN16 | U1.6 (RC1/AN16) |
| 3 | AN17 | U1.7 (RC2/AN17) |
| 2 | AN18 | U1.8 (RC3/AN18) |
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |

## JP1 · Reset access

MCLR reaches U1 through R15 and has a pull-up at R12.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 1 | MCLR | C13.1, JP2.6, R12.1, R15.1, S1.3 (2) |

## JP9 · Ground row

All six contacts join the shared return.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 65 more in the pin evidence |
| 2 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 65 more in the pin evidence |
| 3 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 65 more in the pin evidence |
| 4 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 65 more in the pin evidence |
| 5 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 65 more in the pin evidence |
| 6 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 65 more in the pin evidence |

## JP11 · I2C port 2

SDA2 and SCL2 reach U1 alongside 3.3V and ground.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C4.1, JP5.5, JP8.6, JP16.4, R1.2, R2.2, R4.2, R10.2, R11.2, U5.VOUT (OUT), C21.1 and 21 more in the pin evidence |
| 4 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 1 | SCL2 | R7.1, U1.58 (RA2/SCL2) |
| 2 | SDA2 | R9.1, U1.59 (RA3/SDA2) |

## JP10 · Interrupts

INT1 and INT2 reach U1 on separate contacts.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT1 | U1.18 (RA12/INT1) |
| 1 | INT2 | U1.19 (RA13/INT2) |

## O1 · Servo output 1

U1 drives O1 alongside SVCC and ground. Check SJ1.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O1 | U1.72 (RD0/OC1) |
| 2 | SVCC | JP4.2, O2.2, O3.2, O4.2, O5.2, O6.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O2 · Servo output 2

U1 drives O2 alongside SVCC and ground. Check SJ1.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O2 | U1.76 (RD1/OC2) |
| 2 | SVCC | JP4.2, O1.2, O3.2, O4.2, O5.2, O6.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O3 · Servo output 3

U1 drives O3 alongside SVCC and ground. Check SJ1.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O3 | U1.77 (RD2/OC3) |
| 2 | SVCC | JP4.2, O1.2, O2.2, O4.2, O5.2, O6.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O4 · Servo output 4

U1 drives O4 alongside SVCC and ground. Check SJ1.

[Highlight B51](functional_blocks.html#B51) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O4 | U1.78 (RD3/OC4) |
| 2 | SVCC | JP4.2, O1.2, O2.2, O3.2, O5.2, O6.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O5 · Servo output 5

U1 drives O5 alongside SVCC and ground. Check SJ1.

[Highlight B52](functional_blocks.html#B52) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O5 | U1.81 (RD4/OC5) |
| 2 | SVCC | JP4.2, O1.2, O2.2, O3.2, O4.2, O6.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O6 · Servo output 6

U1 drives O6 alongside SVCC and ground. Check SJ1.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O6 | U1.82 (RD5/OC6) |
| 2 | SVCC | JP4.2, O1.2, O2.2, O3.2, O4.2, O5.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O7 · Servo output 7

U1 drives O7 alongside SVCC and ground. Check SJ1.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O7 | U1.83 (RD6/OC7) |
| 2 | SVCC | JP4.2, O1.2, O2.2, O3.2, O4.2, O5.2, O6.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## O8 · Servo output 8

U1 drives O8 alongside SVCC and ground. Check SJ1.

[Highlight B55](functional_blocks.html#B55) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | O8 | U1.84 (RD7/OC8) |
| 2 | SVCC | JP4.2, O1.2, O2.2, O3.2, O4.2, O5.2, O6.2, O7.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## I1 · Servo input 1

Pin 3 reaches U1 I1 through R22. VCC and ground accompany the signal.

[Highlight B56](functional_blocks.html#B56) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I1-Pad3) | R22.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I2.2, I3.2, I4.2, I5.2 and 6 more in the pin evidence |

## I2 · Servo input 2

Pin 3 reaches U1 I2 through R21. VCC and ground accompany the signal.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I2-Pad3) | R21.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I3.2, I4.2, I5.2 and 6 more in the pin evidence |

## I3 · Servo input 3

Pin 3 reaches U1 I3 through R18. VCC and ground accompany the signal.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I3-Pad3) | R18.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I2.2, I4.2, I5.2 and 6 more in the pin evidence |

## I4 · Servo input 4

Pin 3 reaches U1 I4 through R17. VCC and ground accompany the signal.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I4-Pad3) | R17.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I2.2, I3.2, I5.2 and 6 more in the pin evidence |

## I5 · Servo input 5

Pin 3 reaches U1 I5 through R23. VCC and ground accompany the signal.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I5-Pad3) | R23.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I2.2, I3.2, I4.2 and 6 more in the pin evidence |

## I6 · Servo input 6

Pin 3 reaches U1 I6 through R20. VCC and ground accompany the signal.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I6-Pad3) | R20.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I2.2, I3.2, I4.2 and 6 more in the pin evidence |

## I7 · Servo input 7

Pin 3 reaches U1 I7 through R19. VCC and ground accompany the signal.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I7-Pad3) | R19.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I2.2, I3.2, I4.2 and 6 more in the pin evidence |

## I8 · Servo input 8

Pin 3 reaches U1 I8 through R16. VCC and ground accompany the signal.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 3 | Net-(I8-Pad3) | R16.2 |
| 2 | VCC | C3.1, C5.A (+), C7.1, R3.2, U3.1 (IN), U3.3 (EN), U5.EN, U5.VIN (IN), I1.2, I2.2, I3.2, I4.2 and 6 more in the pin evidence |

## JP6 · GPS port

GPS_RX and GPS_TX share U6, U9 and U1. Check the 5V contact before connecting.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C6.A (+), C8.1, JP13.2, JP14.2, JP17.2, R6.2, U3.5 (OUT), U9.2 (VCC) |
| 4 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP8.5 and 70 more in the pin evidence |
| 2 | GPS_RX | U1.51 (RF3/U1TX), U6.6 (RX), U9.3 (RX) |
| 1 | GPS_TX | U1.52 (RF2/U1RX), U6.5 (TX), U9.4 (TX) |

## JP8 · SPI port 1

SDI1, SDO1, SCK1 and SS1 reach U1 alongside 3.3V and ground.

[Highlight B65](functional_blocks.html#B65) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C1.1, C4.1, JP5.5, JP11.3, JP16.4, R1.2, R2.2, R4.2, R10.2, R11.2, U5.VOUT (OUT), C21.1 and 21 more in the pin evidence |
| 5 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 1 | SCK1 | U1.55 (RF6/SCK1) |
| 3 | SDI1 | U1.54 (RF7/SDI1) |
| 2 | SDO1 | U1.53 (RF8/SDO1) |
| 4 | SS1 | U1.23 (RB2/SS1) |

## JP5 · Serial 2

RX2, TX2, CTS2 and RTS2 join U1 with 3.3V and ground.

[Highlight B66](functional_blocks.html#B66) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C4.1, JP8.6, JP11.3, JP16.4, R1.2, R2.2, R4.2, R10.2, R11.2, U5.VOUT (OUT), C21.1 and 21 more in the pin evidence |
| 7 | CTS2 | U1.40 (RF12/U2CTS) |
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP6.4, JP8.5, JP9.1 and 69 more in the pin evidence |
| 6 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP6.4, JP8.5, JP9.1 and 69 more in the pin evidence |
| 2 | RTS2 | U1.39 (RF13/U2RTS) |
| 4 | RX2 | U1.49 (RF4/U2RX) |
| 3 | TX2 | U1.50 (RF5/U2TX) |

## JP4 · Servo supply

SVCC feeds O1 to O8. Verify SJ1 and polarity.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 2 | SVCC | O1.2, O2.2, O3.2, O4.2, O5.2, O6.2, O7.2, O8.2, OUTPUT1.1, OUTPUT2.A (+), SJ1.2 |

## JP15 · Port A

RA1 and RA4 reach U1. Pin 1 is unassigned.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RA1 | U1.38 (RA1) |
| 3 | RA4 | U1.60 (RA4/TDI) |
| 1 | unconnected-(JP15-Pad1) | — |

## JP16 · CAN logic

CRX and CTX reach U1 with 3.3V and ground. Use a transceiver for the differential bus.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C4.1, JP5.5, JP8.6, JP11.3, R1.2, R2.2, R4.2, R10.2, R11.2, U5.VOUT (OUT), C21.1 and 21 more in the pin evidence |
| 2 | CRX | U1.87 (RF0/C1RX1) |
| 1 | CTX | U1.88 (RF1/C1TX1) |
| 3 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |

## JP7 · Analog and port A

AN23, AN24 and RA5 reach U1.

[Highlight B70](functional_blocks.html#B70) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AN23 | U1.92 (RA7/AN23) |
| 2 | AN24 | U1.93 (RE0/AN24) |
| 1 | RA5 | U1.61 (RA5/TDO) |

## JP13 · 5V supply

5V and ground repeat the supply at U3 and JP6.

[Highlight B71](functional_blocks.html#B71) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C6.A (+), C8.1, JP6.3, JP14.2, JP17.2, R6.2, U3.5 (OUT), U9.2 (VCC) |
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |

## JP14 · 5V supply

5V and ground repeat the supply at U3 and JP6.

[Highlight B72](functional_blocks.html#B72) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C6.A (+), C8.1, JP6.3, JP13.2, JP17.2, R6.2, U3.5 (OUT), U9.2 (VCC) |
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |

## JP17 · 5V supply

5V and ground repeat the supply at U3 and JP6.

[Highlight B73](functional_blocks.html#B73) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C6.A (+), C8.1, JP6.3, JP13.2, JP14.2, R6.2, U3.5 (OUT), U9.2 (VCC) |
| 1 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |

## JP2 · dsPIC programming

PGEC2 and PGED2 reach U1 with MCLR through R15. Check target 3.3V.

[Highlight B74](functional_blocks.html#B74) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C4.1, JP5.5, JP8.6, JP11.3, JP16.4, R1.2, R2.2, R4.2, R10.2, R11.2, U5.VOUT (OUT) and 21 more in the pin evidence |
| 4 | GND | C1.2, C3.2, C4.2, C5.C (-), C6.C (-), C7.2, C8.2, C10.2, C11.2, JP5.1, JP5.6, JP6.4 and 70 more in the pin evidence |
| 6 | MCLR | C13.1, JP1.1, R12.1, R15.1, S1.3 (2) |
| 2 | PGEC2 | U1.74 (RC14/PGEC2) |
| 3 | PGED2 | U1.73 (RC13/PGED2) |
| 1 | unconnected-(JP2-Pad1) | — |
