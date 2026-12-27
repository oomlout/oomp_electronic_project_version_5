# Logomatic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U4 LPC213X versus LPC 2148 legend. R18 to R20 are beyond the 60.96 mm outline.

## JP4 · External SPI

CS1, MISO1, MOSI1 and SCK1 access the second U4 port independently of J1.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CS1 | U4.55 ((MAT1.3/SSEL1/EINT3)P0.20) |
| 3 | MISO1 | U4.53 ((CAP1.3/MISO1/MAT1.3)P0.18) |
| 2 | MOSI1 | U4.54 ((MAT1.2/MOSI1/CAP1.2)P0.19) |
| 4 | SCK1 | U4.47 ((CAP1.2/SCK1/MAT1.2)P0.17) |

## JP5 · Second serial port

RXI-1 and TXO-1 reach U4 alongside RAW, USB_VIN and VCC. Keep the supplies distinct.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C2.2, C3.2, C4.2, C7.2, C8.2, C9.2, C10.2, C11.2, C13.1, C14.1, C15.1, C16.1 and 27 more in the pin evidence |
| 1 | RAW | R16.1, S1.1 (O), U2.1 (IN), U2.3 (EN) |
| 6 | RXI-1 | U4.34 ((RXD1/PWM6/EINT3)P0.9) |
| 5 | TXO-1 | U4.33 ((TXD1/PWM4/A1.1)P0.8) |
| 2 | USB_VIN | C2.1, R8.2, R14.2, X1.VBUS1 (VCC), C17.1, R3.2, U1.4 (VIN) |
| 3 | VCC | C7.1, C8.1, C9.1, C10.1, C11.1, J1.VCC, JP1.6, Q4.2 (E), R1.2, R4.1, R5.1, R7.1 and 14 more in the pin evidence |

## JP6 · Logger channels

P1 through P8 and STOP reach U4 with a common return.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C2.2, C3.2, C4.2, C7.2, C8.2, C9.2, C10.2, C11.2, C13.1, C14.1, C15.1, C16.1 and 27 more in the pin evidence |
| 2 | P1 | U4.15 ((AD0.3/EINT3/CAP0.0)P0.30) |
| 3 | P2 | U4.14 ((AD0.2/CAP0.3/MAT0.3)P0.29) |
| 4 | P3 | U4.13 ((AD0.1/CAP0.2/MAT0.2)P0.28) |
| 5 | P4 | U4.9 ((AD0.4/AOUT)P0.25) |
| 6 | P5 | U4.2 ((AD1.7/CAP0.0/MAT0.0)P0.22) |
| 7 | P6 | U4.1 ((PWM5/AD1.6/CAP1.3)P0.21) |
| 8 | P7 | U4.35 ((RTS1/CAP1.0/AD1.2)P0.10) |
| 9 | P8 | U4.38 ((DSR1/MAT1.0/AD1.3)P0.12) |
| 1 | STOP | U4.26 ((SDA0/MAT0.0/EINT1)P0.3), C1.1, R6.1, S2.3 |

## JP1 · Serial loader

RXI-0 and TXO-0 join U4 with BSL and reset. Check VCC.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BSL | R7.2, U4.41 ((DCD1/EINT1/SDA1)P0.14) |
| 5 | GND | C2.2, C3.2, C4.2, C7.2, C8.2, C9.2, C10.2, C11.2, C13.1, C14.1, C15.1, C16.1 and 27 more in the pin evidence |
| 2 | RST | R1.1, S3.3, S3.4, U4.57 (RESET) |
| 4 | RXI-0 | U4.21 ((RXD0/PWM3/EINT0)P0.1) |
| 3 | TXO-0 | U4.19 ((TXD0/PWM1)P0.0) |
| 6 | VCC | C7.1, C8.1, C9.1, C10.1, C11.1, J1.VCC, Q4.2 (E), R1.2, R4.1, R5.1, R7.1, R13.2 and 14 more in the pin evidence |
