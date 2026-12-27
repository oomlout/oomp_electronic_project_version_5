# Purpletooth Jamboree · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm D4 to D6. BA340A values conflict with the B340A device designation.

## JP21 · Mute link

The pads expose the active-low mute input of U3 and ground.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 28 more in the pin evidence |
| 2 | N$1 | R27.2, U3.5 (~{MUTE}) |

## JP22 · Reset tap

Ground and U1 reset repeat S8.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 28 more in the pin evidence |
| 2 | !RESET | R10.1, U1.44 (~{RESET}), S8.2 |

## JP3 · Regulator enable

VREGEN and 3.3V parallel S1 at U1.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 21 more in the pin evidence |
| 2 | VREGEN | U1.28 (VREGEN), S1.2 |

## JP4 · PIO button

S2 parallels this contact. R28 reaches U1 PIO_0 from the switched side.

[Highlight B65](functional_blocks.html#B65) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 21 more in the pin evidence |
| 2 | N$10 | R28.1, S2.2 |

## JP5 · PIO button

S3 parallels this contact. R29 reaches U1 PIO_1 from the switched side.

[Highlight B66](functional_blocks.html#B66) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 21 more in the pin evidence |
| 2 | N$11 | R29.1, S3.2 |

## JP7 · PIO button

S4 parallels this contact. R30 reaches U1 PIO_2 from the switched side.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 21 more in the pin evidence |
| 2 | N$14 | R30.1, S4.2 |

## JP8 · PIO button

S5 parallels this contact. R31 reaches U1 PIO_4 from the switched side.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 21 more in the pin evidence |
| 2 | N$15 | R31.1, S5.2 |

## JP9 · PIO button

S6 parallels this contact. R32 reaches U1 PIO_5 from the switched side.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 21 more in the pin evidence |
| 2 | N$22 | R32.1, S6.2 |

## JP18 · Stereo input

L_IN and R_IN parallel JP14 and feed the BC127 mic paths. Check S7.

[Highlight B70](functional_blocks.html#B70) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 28 more in the pin evidence |
| 1 | L_IN | JP14.RING, L2.1 |
| 2 | R_IN | JP14.TIP, L1.1 |

## JP20 · Stereo output

L_OUT and R_OUT join U3 and JP13. Both channels share ground.

[Highlight B71](functional_blocks.html#B71) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 28 more in the pin evidence |
| 1 | L_OUT | C9.1, JP13.RING, R18.1, U3.3 (OUTR) |
| 2 | R_OUT | C14.1, JP13.TIP, R24.1, U3.12 (OUTL) |

## JP10 · Touch channels

CAP_SENSE 1 to 4 reach U1. No supply or return is on the row.

[Highlight B72](functional_blocks.html#B72) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CAP_SENSE-4 | U1.8 (CAP_SENSE_4) |
| 4 | CAP_SENSE_1 | U1.7 (CAP_SENSE_1) |
| 1 | CAP_SENSE_2 | U1.10 (CAP_SENSE_2) |
| 2 | CAP_SENSE_3 | U1.9 (CAP_SENSE_3) |

## JP15 · BC127 access

AIO_1, PIO_3, PIO_6 and PIO_7 reach U1.

[Highlight B73](functional_blocks.html#B73) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AIO_1 | U1.12 (AIO_1), R33.1 |
| 2 | PIO_3 | U1.51 (PIO_3) |
| 4 | PIO_6 | U1.5 (PIO_6) |
| 3 | PIO_7 | U1.6 (PIO_7) |

## JP12 · PCM or SPI

U1 CLK, IN, OUT and SYNC share the MOSI, MISO, clock and select paths. Verify SPI/PCM mode.

[Highlight B74](functional_blocks.html#B74) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 28 more in the pin evidence |
| 2 | PCM_CLK/CLK | U1.47 (PCM_CLK/CLK) |
| 4 | PCM_IN/MOSI | U1.49 (PCM_IN/MOSI) |
| 5 | PCM_OUT/MISO | U1.48 (PCM_OUT/MISO) |
| 3 | PCM_SYNC/CSB | U1.46 (PCM_SYNC/CSB) |
| 6 | SPI_!PCM | U1.45 (SPI_~{PCM}) |

## JP17 · BC127 analog pairs

Stereo MIC and SPKR pairs reach U1 with MIC_BIAS_A and ground. S7 selects mic bias or ground.

[Highlight B75](functional_blocks.html#B75) · Physical role `connector/header/audio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 28 more in the pin evidence |
| 2 | MIC_BIAS_A | U1.17 (MIC_BIAS_A), S7.1, S7.4 |
| 4 | MIC_LN | U1.20 (MIC_LN), C19.1, L2.2, R26.2 |
| 3 | MIC_LP | U1.21 (MIC_LP), R26.1, S7.2 |
| 6 | MIC_RN | U1.18 (MIC_RN), C18.1, L1.2, R25.2 |
| 5 | MIC_RP | U1.19 (MIC_RP), R25.1, S7.5 |
| 10 | SPKR_LN | U1.13 (SPKR_LN), C6.1 |
| 9 | SPKR_LP | U1.14 (SPKR_LP), C8.1 |
| 8 | SPKR_RN | U1.15 (SPKR_RN), C13.1 |
| 7 | SPKR_RP | U1.16 (SPKR_RP), C11.1 |

## JP11 · LED controls

LED_0 through LED_2 reach U1 alongside 3.3V contacts.

[Highlight B76](functional_blocks.html#B76) · Physical role `connector/header/control`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 19 more in the pin evidence |
| 3 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 19 more in the pin evidence |
| 5 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 19 more in the pin evidence |
| 2 | LED_0 | U1.37 (LED_0), D2.C |
| 4 | LED_1 | U1.38 (LED_1), D3.C |
| 6 | LED_2 | U1.39 (LED_2), D1.C |

## JP16 · Power distribution

The contacts repeat U1 supply and ground.

[Highlight B77](functional_blocks.html#B77) · Physical role `connector/header/power`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 18 more in the pin evidence |
| 3 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 18 more in the pin evidence |
| 5 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 18 more in the pin evidence |
| 7 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R6.2, R10.2, U1.33 (VDD_PADS), U2.5 (OUT), C17.1, R27.1, U3.9 (VDD) and 18 more in the pin evidence |
| 2 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 25 more in the pin evidence |
| 4 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 25 more in the pin evidence |
| 6 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 25 more in the pin evidence |
| 8 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND) and 25 more in the pin evidence |

## JP1 · FTDI serial

5V_RX, 5V_TX, CTS and RTS share the two rows. Check DTR versus handshake pin names and V_FTDI.

[Highlight B78](functional_blocks.html#B78) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| CTS | 5V_CTS | JP19.P$1 (DTR), R9.2 |
| DTR | 5V_RTS | JP19.P$5 (CTS), Q2.3 (D), R7.1 |
| RXI | 5V_RX | JP19.P$3 (RXI), R8.2 |
| TXO | 5V_TX | JP19.P$2 (TXO), Q1.3 (D), R5.1 |
| GND | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP2.GND1 (GND), JP6.1 (2), JP12.1, JP19.P$6 (GND), U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 28 more in the pin evidence |
| VCC | V_FTDI | D5.A, JP19.P$4 (VCC) |

## JP19 · FTDI serial

5V_RX, 5V_TX, CTS and RTS share the two rows. Check DTR versus handshake pin names and V_FTDI.

[Highlight B79](functional_blocks.html#B79) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | 5V_CTS | JP1.CTS (5), R9.2 |
| P$5 | 5V_RTS | JP1.DTR (1), Q2.3 (D), R7.1 |
| P$3 | 5V_RX | JP1.RXI (2), R8.2 |
| P$2 | 5V_TX | JP1.TXO (3), Q1.3 (D), R5.1 |
| P$6 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP2.GND1 (GND), JP6.1 (2), JP12.1, U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 28 more in the pin evidence |
| P$4 | V_FTDI | D5.A, JP1.VCC (4) |
