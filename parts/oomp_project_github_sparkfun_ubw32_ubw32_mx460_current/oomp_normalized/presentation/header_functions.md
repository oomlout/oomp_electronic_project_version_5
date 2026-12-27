# UBW32 MX460 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · PIC32 I/O

RA6 and RA7 through RG15 include RC13 and RC14 on the oscillator path. Check clock loading.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 24 | /RA6 | U1.91 (TRCLK/RA6) |
| 25 | /RA7 | U1.92 (TRD3/RA7) |
| 38 | /RC1 | U1.6 (T2CK/RC1) |
| 39 | /RC2 | U1.7 (T3CK/RC2) |
| 40 | /RC3 | U1.8 (T4CK/RC3) |
| 9 | /RC13 | C17.1, Q2.X1 (1), U1.73 (SOSCI/CN1/RC13) |
| 10 | /RC14 | C16.1, Q2.X2 (2), U1.74 (SOSCO/T1CK/CN0/RC14) |
| 8 | /RD0 | U1.72 (SDO1/OC1/INT0/RD0) |
| 11 | /RD1 | U1.76 (OC2/RD1) |
| 12 | /RD2 | U1.77 (OC3/RD2) |
| 13 | /RD3 | U1.78 (OC4/RD3) |
| 16 | /RD4 | U1.81 (PMWR/OC5/CN13/RD4) |
| 17 | /RD5 | U1.82 (PMRD/CN14/RD5) |
| 18 | /RD6 | U1.83 (PMD14/CN15/RD6) |
| 19 | /RD7 | U1.84 (PMD15/CN16/RD7) |
| 4 | /RD8 | U1.68 (IC1/RTCC/RD8) |
| 5 | /RD9 | U1.69 (IC2/SS1/RD9) |
| 6 | /RD10 | U1.70 (IC3/SCKI/PMCS2/PMA15/RD10) |
| 7 | /RD11 | U1.71 (IC4/PMCS1/PMA14/RD11) |
| 14 | /RD12 | U1.79 (PMD12/IC5/RD12) |
| 15 | /RD13 | U1.80 (PMD13/CN19/RD13) |
| 26 | /RE0 | LED3.C, U1.93 (PMD0/RE0) |
| 27 | /RE1 | LED2.C, U1.94 (PMD1/RE1) |
| 31 | /RE2 | LED1.C, U1.98 (PMD2/RE2) |
| 32 | /RE3 | U1.99 (PMD3/RE3), USB0.C |
| 33 | /RE4 | U1.100 (PMD4/RE4) |
| 35 | /RE5 | U1.3 (PMD5/RE5) |
| 36 | /RE6 | R5.2, U1.4 (PMD6/RE6), USER0.3, USER0.4 |
| 37 | /RE7 | PROGRAM0.3, PROGRAM0.4, R3.2, U1.5 (PMD7/RE7) |
| 20 | /RF0 | U1.87 (PMD11/RF0) |
| 21 | /RF1 | U1.88 (PMD10/RF1) |
| 23 | /RG0 | U1.90 (PMD8/RG0) |
| 22 | /RG1 | U1.89 (PMD9/RG1) |
| 29 | /RG12 | U1.96 (TRD1/RG12) |
| 30 | /RG13 | U1.97 (TRD0/RG13) |
| 28 | /RG14 | U1.95 (TRD2/RG14) |
| 34 | /RG15 | U1.1 (RG15) |
| 3 | 3.3V | C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C13.1, J4.38, J5.2, R3.1, R4.2, R5.1 and 17 more in the pin evidence |
| 2 | 5V | C12.1, F1.2, J4.39, U2.3 (IN), UNK5.1 |
| 1 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.C (-), C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 32 more in the pin evidence |

## J4 · PIC32 I/O

RA0 through RG9 include the shared VPP reset and programming path.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | /RA0 | U1.17 (TMS/RA0) |
| 19 | /RA1 | U1.38 (TCK/RA1) |
| 32 | /RA2 | U1.58 (SCL2/RA2) |
| 33 | /RA3 | U1.59 (SDA2/RA3) |
| 34 | /RA4 | U1.60 (TDI/RA4) |
| 35 | /RA5 | U1.61 (TDO/RA5) |
| 13 | /RA9 | U1.28 (PMA7/VREF-/CVREF-/RA9) |
| 14 | /RA10 | U1.29 (PMA6/VREF+/CVREF+/RA10) |
| 36 | /RA14 | U1.66 (SCL1/INT3/RA14) |
| 37 | /RA15 | U1.67 (SDA1/INT4/RA15) |
| 12 | /RB3 | U1.22 (C2IN+/AN3/CN5/RB3) |
| 11 | /RB4 | U1.21 (C1IN-/AN4/CN6/RB4) |
| 10 | /RB5 | U1.20 (VBUSON/C1IN+/AN5/CN7/RB5) |
| 15 | /RB8 | U1.32 (C1OUT/AN8/RB8) |
| 16 | /RB9 | U1.33 (C2OUT/AN9/RB9) |
| 17 | /RB10 | U1.34 (CVREFOUT/PMA13/AN10/RB10) |
| 18 | /RB11 | U1.35 (PMA12/AN11/RB11) |
| 22 | /RB12 | U1.41 (PMA11/AN12/RB12) |
| 23 | /RB13 | U1.42 (PMA10/AN13/RB13) |
| 24 | /RB14 | U1.43 (PMALH/PMA1/AN14/RB14) |
| 25 | /RB15 | U1.44 (PMALL/PMA0/AN15/OCFB/CN12/RB15) |
| 1 | /RC4 | U1.9 (SDI1/T5CK/RC4) |
| 26 | /RD14 | U1.47 (CN20/U1CTS/RD14) |
| 27 | /RD15 | U1.48 (U1RTS/BCLK1/CN21/RD15) |
| 8 | /RE8 | U1.18 (INT1/RE8) |
| 9 | /RE9 | U1.19 (INT2/RE9) |
| 30 | /RF2 | U1.52 (U1RX/RF2) |
| 28 | /RF4 | U1.49 (PMA9/U2RX/CN17/RF4) |
| 29 | /RF5 | U1.50 (PMA8/U2TX/CN18/RF5) |
| 31 | /RF8 | U1.53 (U1TX/RF8) |
| 21 | /RF12 | U1.40 (U2CTS/RF12) |
| 20 | /RF13 | U1.39 (U2RTS/BCLK2/RF13) |
| 2 | /RG6 | U1.10 (PMA5/SCK2/CN8/RG6) |
| 3 | /RG7 | U1.11 (PMA4/SDI2/CN9/RG7) |
| 4 | /RG8 | U1.12 (PMA3/SDO2/CN10/RG8) |
| 6 | /RG9 | U1.14 (PMA2/SS2/CN11/RG9) |
| 5 | /VPP | J5.1, R10.2, RESET0.3, RESET0.4, U1.13 (MCLR) |
| 38 | 3.3V | C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C13.1, J3.3, J5.2, R3.1, R4.2, R5.1 and 17 more in the pin evidence |
| 39 | 5V | C12.1, F1.2, J3.2, U2.3 (IN), UNK5.1 |
| 40 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.C (-), C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 32 more in the pin evidence |

## GND0 · Rail access

GND to U1.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.C (-), C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 32 more in the pin evidence |

## UNK3.3 · Rail access

3.3V to U1.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C13.1, J3.3, J4.38, J5.2, R3.1, R4.2 and 17 more in the pin evidence |

## UNK5 · Rail access

5V to U2.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C12.1, F1.2, J3.2, J4.39, U2.3 (IN) |

## J1 · External input

Parallel with J2 upstream of D1. Check polarity and selector settings.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.C (-), C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 32 more in the pin evidence |
| 2 | Net-(D1-PadA) | D1.A, J2.2 |

## JP1 · VBUS link

A shunt can tie VBUS to 5V_ALT. Verify source selection and backfeed risk.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /5V_ALT | C2.1, PWR_SEL0.1 (3), PWR_SEL0.4 (6), R16.1, U3.2 (OUT) |
| 2 | /VBUS | C3.1, J6.1, J7.VBUS, J8.VBUS, PWR_SEL0.3 (1), PWR_SEL0.6 (4), U1.54 (VBUS) |

## J6 · USB fanout

D+ and D- share both sockets. Check USBID and VBUS before using a connector.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | /D+ | J7.D+, J8.D+, U1.57 (D+/RG2) |
| 2 | /D- | J7.D-, J8.D-, U1.56 (D-/RG3) |
| 4 | /USBID | J8.ID (USB_ID), R9.1, U1.51 (USBID/RF3) |
| 1 | /VBUS | C3.1, J7.VBUS, J8.VBUS, JP1.2, PWR_SEL0.3 (1), PWR_SEL0.6 (4), U1.54 (VBUS) |
| 5 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.C (-), C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 32 more in the pin evidence |

## J5 · PIC programming

PGC, PGD and VPP reach the PIC32 alongside RB0 to RB2 and the target rails.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | /PGC | U1.26 (PGC2/EMUC2/AN6/OCFA/RB6) |
| 4 | /PGD | U1.27 (PGD2/EMUD2/AN7/RB7) |
| 8 | /RB0 | U1.25 (PGD1/EMUD1/AN0/CN2/RB0) |
| 7 | /RB1 | U1.24 (PGC1/EMUC1/AN1/CN3/RB1) |
| 6 | /RB2 | U1.23 (C2IN-/AN2/CN4/RB2) |
| 1 | /VPP | J4.5, R10.2, RESET0.3, RESET0.4, U1.13 (MCLR) |
| 2 | 3.3V | C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C13.1, J3.3, J4.38, R3.1, R4.2, R5.1 and 17 more in the pin evidence |
| 3 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.C (-), C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 32 more in the pin evidence |
