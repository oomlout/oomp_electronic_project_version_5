# Ei Bot Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Direction control

DIR_1, DIR_2 and ENABLE_1 share the driver controls. Check 5V_SVO and 3.3V.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | C1.1, C3.1, C16.2, C17.A (+), C18.2, C19.2, IC1.P$15 (VDD), IC2.P$15 (VDD), IC3.28 (VDD), IC3.37 (VUSB), IC3.7 (VDD), IC4.4 (OUT) and 12 more in the pin evidence |
| 10 | 5V_SVO | J5.10, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 6 | DIR_1 | IC1.P$19 (DIR), IC3.5 (RD7/PMD7/RP24), LED1.A |
| 5 | DIR_2 | IC2.P$19 (DIR), IC3.3 (RD5/PMD5/RP22), LED2.A |
| 7 | ENABLE_1 | IC1.P$2 (ENABLE), IC3.25 (RE0/AN5/PMRD), R5.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 51 more in the pin evidence |
| 12 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 51 more in the pin evidence |
| 8 | RA1 | IC3.20 (RA1/AN1/C2INA/PMA7/RP1) |
| 9 | RA3 | IC3.22 (RA3/AN3/VREF+/C1INB) |
| 4 | RC0 | IC3.32 (RC0/TIOSO/T1CKI/RP11) |
| 3 | RD0 | IC3.38 (RD0/PMD0/SCL2) |
| 2 | RD1 | IC3.39 (RD1/PMD1/SDA2) |

## J5 · Step control

STEP_1, STEP_2, ENABLE_2 and REF_RA0 share driver paths. Check 5V_SVO and 3.3V.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | C1.1, C3.1, C16.2, C17.A (+), C18.2, C19.2, IC1.P$15 (VDD), IC2.P$15 (VDD), IC3.28 (VDD), IC3.37 (VUSB), IC3.7 (VDD), IC4.4 (OUT) and 12 more in the pin evidence |
| 10 | 5V_SVO | J4.10, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 5 | ENABLE_2 | IC2.P$2 (ENABLE), IC3.35 (RC1/T1OSI/~{UOE}/RP12), R6.2 |
| 12 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 8 | RA2 | IC3.21 (RA2/AN2/VREF-/CVREF-/C2INB) |
| 7 | RA5 | IC3.24 (RA5/AN4/~{SS1}/HLVDIN/RVC/RP2) |
| 3 | RC2 | IC3.36 (RC2/AN11/CTPLS/RP13), R14.2 |
| 1 | RC6 | IC3.44 (RC6/PMA5/TX1/CK1/RP17) |
| 2 | RC7 | IC3.1 (RC7/PMA4/RX1/DT1/SDO1/RP18), R12.2, R17.1 |
| 9 | REF_RA0 | IC1.P$17 (REF), IC2.P$17 (REF), IC3.19 (RA0/AN0/C1INA/ULPWU/PMA6/RP0), R11.2 (WIPER), TP3.1 |
| 6 | STEP_1 | IC1.P$16 (STEP), IC3.4 (RD6/PMD6/RP23) |
| 4 | STEP_2 | IC2.P$16 (STEP), IC3.2 (RD4/PMD4/RP21) |

## JP2 · Servo I/O

5V_SVO to J4. GND to IC1. RB0 to IC3.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB0 | IC3.8 (RB0/AN12/INT0/RP3) |

## JP3 · Servo I/O

5V_SVO to J4. GND to IC1. RB2 to IC3.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP2.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB2 | IC3.10 (RB2/AN8/CTEDG1/PMA3/VMO/REFO/RP5) |

## JP4 · Servo I/O

5V_SVO to J4. GND to IC1. RB3 to IC3.

[Highlight B65](functional_blocks.html#B65) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP2.2, JP3.2, JP5.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB3 | IC3.11 (RB3/AN9/CTEDG2/PMA2/VPO/RP6) |

## JP5 · Servo I/O

5V_SVO to J4. GND to IC1. RB4 to IC3.

[Highlight B66](functional_blocks.html#B66) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP2.2, JP3.2, JP4.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB4 | IC3.14 (RB4/PMA1/KPIO/SCK1/SCL1/RP7) |

## JP6 · Servo I/O

5V_SVO to J4. GND to IC1. RB5 to IC3.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB5 | IC3.15 (RB5/PMA0/KBI1/SDI1/SDA1/RP8) |

## JP7 · Servo I/O

5V_SVO to J4. GND to IC1. RB6 to IC3.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB6 | IC3.16 (RB6/KBI2/PGC/RP9), J8.5 |

## JP8 · Servo I/O

5V_SVO to J4. GND to IC1. RB7 to IC3.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB7 | IC3.17 (RB7/KBI3/PGD/RP10), J8.4 |

## JP1 · Servo I/O

5V_SVO to J4. GND to IC1. RB1 to IC3.

[Highlight B70](functional_blocks.html#B70) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V_SVO | J4.10, J5.10, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP12.2, JP13.2 |
| 1 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 3 | RB1 | IC3.9 (RB1/AN10/PMBE/RTCC/RP4), TP6.P$1 (1) |

## JP10 · Stepper outputs

M2_OUT1A to IC2. M2_OUT1B to IC2. M2_OUT2A to IC2. M2_OUT2B to IC2.

[Highlight B71](functional_blocks.html#B71) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | M2_OUT1A | IC2.P$24 (OUT1A), UNK2MM2.2 |
| 1 | M2_OUT1B | IC2.P$21 (OUT1B), UNK2MM2.1 |
| 3 | M2_OUT2A | IC2.P$26 (OUT2A), UNK2MM2.3 |
| 4 | M2_OUT2B | IC2.P$1 (OUT2B), UNK2MM2.4 |

## JP9 · Stepper outputs

M1_OUT1A to IC1. M1_OUT1B to IC1. M1_OUT2A to IC1. M1_OUT2B to IC1.

[Highlight B72](functional_blocks.html#B72) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | M1_OUT1A | IC1.P$24 (OUT1A), UNK2MM1.2 |
| 1 | M1_OUT1B | IC1.P$21 (OUT1B), UNK2MM1.1 |
| 3 | M1_OUT2A | IC1.P$26 (OUT2A), UNK2MM1.3 |
| 4 | M1_OUT2B | IC1.P$1 (OUT2B), UNK2MM1.4 |

## J8 · PIC programming

MCLR, RB6 and RB7 reach IC3. Check external loads at JP7 and JP8.

[Highlight B79](functional_blocks.html#B79) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C16.2, C17.A (+), C18.2, C19.2, IC1.P$15 (VDD), IC2.P$15 (VDD), IC3.28 (VDD), IC3.37 (VUSB), IC3.7 (VDD), IC4.4 (OUT) and 12 more in the pin evidence |
| 3 | GND | C1.2, C3.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-), C14.-, C15.1, C16.1 and 52 more in the pin evidence |
| 1 | MCLR | IC1.P$12 (RESET), IC2.P$12 (RESET), IC3.18 (~{MCLR}), R22.1, SW2.3 |
| 5 | RB6 | IC3.16 (RB6/KBI2/PGC/RP9), JP7.3 |
| 4 | RB7 | IC3.17 (RB7/KBI3/PGD/RP10), JP8.3 |
