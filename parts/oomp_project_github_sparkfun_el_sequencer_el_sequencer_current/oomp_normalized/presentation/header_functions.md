# EL Sequencer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · FTDI serial

TXO, FTDI_RXI via R3/R4 and DTR via R5/R6 and C5 to U3. Includes 5VUSB and returns.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5VUSB | S1.3, S1.6 |
| 1 | FTDI_DTR | R5.2 |
| 3 | FTDI_RXI | R3.2 |
| 5 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP2.1, JP4.1, JP5.6 and 22 more in the pin evidence |
| 6 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP2.1, JP4.1, JP5.6 and 22 more in the pin evidence |
| 2 | TXO | U3.31 (PD1(TXD)), U4-DNP0.3 (DIN) |

## JP2 · Analog row

ADC2-7 from U3 with VCC and ground.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | ADC_2 | U3.25 (PC2(ADC2)) |
| 7 | ADC_3 | U3.26 (PC3(ADC3)) |
| 6 | ADC_4 | U3.27 (PC4(ADC4/SDA)) |
| 5 | ADC_5 | U3.28 (PC5(ADC5/SCL)) |
| 4 | ADC_6* | U3.19 (ADC6) |
| 3 | ADC_7* | U3.22 (ADC7) |
| 1 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP3.5 (CTS), JP3.6 (GND), JP4.1 and 23 more in the pin evidence |
| 2 | VCC | C3.A (+), C4.1, C6.1, C7.1, JP4.8, JP5.2, R7.2, R8.2, U2.5 (OUT), U3.18 (AVCC), U3.20 (AREF), U3.4 (VCC) and 2 more in the pin evidence |

## JP1 · Battery pair

VBATT and ground shared with J1.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP2.1, JP3.5 (CTS), JP3.6 (GND), JP4.1 and 23 more in the pin evidence |
| 2 | VBATT | J1.2, S1.1, S1.4 |

## JP10 · EL channel B

U10 switched terminal and HVGND also reach J5. Verify external supply and assembly.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP11.1 and 5 more in the pin evidence |
| 2 | Net-(U10-T1) | J5.2, R17.2, U10.1 (T1) |

## JP11 · EL channel C

U11 switched terminal and HVGND also reach J6. Verify external supply and assembly.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1 and 5 more in the pin evidence |
| 2 | Net-(U11-T1) | J6.2, R19.2, U11.1 (T1) |

## JP12 · EL channel D

U12 switched terminal and HVGND also reach J7. Verify external supply and assembly.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1 and 5 more in the pin evidence |
| 2 | Net-(U12-T1) | J7.2, R21.2, U12.1 (T1) |

## JP13 · EL channel E

U17 switched terminal and HVGND also reach J8. Verify external supply and assembly.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1 and 5 more in the pin evidence |
| 2 | Net-(U17-T1) | J8.2, R27.2, U17.1 (T1) |

## JP14 · EL channel F

U18 switched terminal and HVGND also reach J9. Verify external supply and assembly.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1 and 5 more in the pin evidence |
| 2 | Net-(U18-T1) | J9.2, R29.2, U18.1 (T1) |

## JP15 · EL channel G

U19 switched terminal and HVGND also reach J10. Verify external supply and assembly.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1 and 5 more in the pin evidence |
| 2 | Net-(U19-T1) | J10.2, R31.2, U19.1 (T1) |

## JP16 · EL channel H

U20 switched terminal and HVGND also reach J11. Verify external supply and assembly.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1 and 5 more in the pin evidence |
| 2 | Net-(U20-T1) | J11.2, R33.2, U20.1 (T1) |

## JP6 · Inverter feed

INV and logic ground shared with J2. Check U1 settings and SJ1.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP2.1, JP3.5 (CTS), JP3.6 (GND) and 23 more in the pin evidence |
| 1 | INV | C2.A (+), J2.2, R2.2, RA0.P$2 (2), SJ1.2, U1.4 (OUT) |

## JP7 · EL supply

HV and HVGND also reach J3. Separate from logic ground.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HV | J3.2, R14.2, R16.2, R18.2, R20.2, R26.2, R28.2, R30.2, R32.2, U9.4 (T2), U10.4 (T2), U11.4 (T2) and 5 more in the pin evidence |
| 2 | HVGND | J3.1, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP9.1, JP10.1, JP11.1 and 5 more in the pin evidence |

## JP9 · EL channel A

U9 switched terminal and HVGND also reach J4. Verify external supply and assembly.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | J3.1, JP7.2, J4.1, J5.1, J6.1, J7.1, J8.1, J9.1, J10.1, J11.1, JP10.1, JP11.1 and 5 more in the pin evidence |
| 2 | Net-(U9-T1) | J4.2, R15.2, U9.1 (T1) |

## JP4 · Radio option

U3 SPI plus CSN, IRQ and CE/SLEEP with VCC and ground for the labelled nRF24L01 option.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CE/SLEEP | U3.24 (PC1(ADC1)), U4-DNP0.9 (DTR) |
| 6 | CSN | U3.14 (PB2(SS/OC1B)) |
| 1 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP2.1, JP3.5 (CTS), JP3.6 (GND) and 23 more in the pin evidence |
| 2 | IRQ | U3.23 (PC0(ADC0)) |
| 3 | MISO | JP5.1, U3.16 (PB4(MISO)) |
| 4 | MOSI | JP5.4, U3.15 (PB3(MOSI/OC2)) |
| 5 | SCK | JP5.3, R9.2, U3.17 (PB5(SCK)) |
| 8 | VCC | C3.A (+), C4.1, C6.1, C7.1, JP2.2, JP5.2, R7.2, R8.2, U2.5 (OUT), U3.18 (AVCC), U3.20 (AREF), U3.4 (VCC) and 2 more in the pin evidence |

## U4-DNP0 · XBee option

DNP labelled footprint. DIN/DOUT reach TXO/RXI, DTR shares CE/SLEEP and SJ2 can link DIO3 to DTR. Includes VCC and ground.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | CE/SLEEP | JP4.7, U3.24 (PC1(ADC1)) |
| 10 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP2.1, JP3.5 (CTS), JP3.6 (GND) and 23 more in the pin evidence |
| 17 | Net-(U4-DNP0-DIO3) | SJ2.1 |
| 2 | RXI | R3.1, R4.2, U3.30 (PD0(RXD)) |
| 3 | TXO | JP3.2 (RXI), U3.31 (PD1(TXD)) |
| 1 | VCC | C3.A (+), C4.1, C6.1, C7.1, JP2.2, JP4.8, JP5.2, R7.2, R8.2, U2.5 (OUT), U3.18 (AVCC), U3.20 (AREF) and 2 more in the pin evidence |
| 12 | unconnected-(U4-DNP0-CTS-Pad12) | — |
| 20 | unconnected-(U4-DNP0-DIO0-Pad20) | — |
| 19 | unconnected-(U4-DNP0-DIO1-Pad19) | — |
| 18 | unconnected-(U4-DNP0-DIO2-Pad18) | — |
| 11 | unconnected-(U4-DNP0-DIO4-Pad11) | — |
| 15 | unconnected-(U4-DNP0-DIO5-Pad15) | — |
| 13 | unconnected-(U4-DNP0-DIO9-Pad13) | — |
| 7 | unconnected-(U4-DNP0-DIO11-Pad7) | — |
| 4 | unconnected-(U4-DNP0-DIO12-Pad4) | — |
| 8 | unconnected-(U4-DNP0-RES-Pad8) | — |
| 14 | unconnected-(U4-DNP0-RES-Pad14) | — |
| 5 | unconnected-(U4-DNP0-RESET-Pad5) | — |
| 6 | unconnected-(U4-DNP0-RSSI-Pad6) | — |
| 16 | unconnected-(U4-DNP0-RTS-Pad16) | — |

## JP5 · AVR programming

MISO, MOSI and SCK plus reset, VCC and ground reach ATMEGA328P U3 for in-system programming.

[Highlight B52](functional_blocks.html#B52) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.C (-), C3.C (-), C4.2, C6.2, C7.2, J1.1, J2.1, JP1.1, JP2.1, JP3.5 (CTS), JP3.6 (GND) and 23 more in the pin evidence |
| 1 | MISO | JP4.3, U3.16 (PB4(MISO)) |
| 4 | MOSI | JP4.4, U3.15 (PB3(MOSI/OC2)) |
| 5 | RST | C5.2, R8.1, S2.1, U3.29 (PC6(/RESET)) |
| 3 | SCK | JP4.5, R9.2, U3.17 (PB5(SCK)) |
| 2 | VCC | C3.A (+), C4.1, C6.1, C7.1, JP2.2, JP4.8, R7.2, R8.2, U2.5 (OUT), U3.18 (AVCC), U3.20 (AREF), U3.4 (VCC) and 2 more in the pin evidence |
