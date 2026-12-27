# Adafruit SIM808 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC1 74VHCT125PW versus ABT technology and Q1 DTC143ZUAT106 versus MUN2211T1 before reuse.

## JP3 · Switched load connection

Pin 1 reaches Q1 collector and D3 anode. Pin 2 reaches VBAT.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(D3-PadA) | D3.A, Q1.C |
| 2 | VBAT | C5.1, C6.1, C7.1, CN2.2, D1.C, D3.C, JP10.2, U2.3 (VBAT), U3.P$4 (VBAT), U3.P$5 (VBAT), U3.P$6 (VBAT) |

## JP10 · Modem serial and audio

RXD and TXD share the row with MIC1 and SPEAKER1 pairs, reset, power key and status signals.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, CHRG0.A, U2.4 (VDD), X2.VBUS |
| 3 | GND | C1.2, C5.2, C6.2, C7.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1), C15.8 (2), C16.5 (2), C16.8 (2), C17.4 (1) and 46 more in the pin evidence |
| 13 | MIC1+ | C14.1, C14.2 (1), C15.1, C15.2 (1), U3.P$19 (MIC1P), X4.1-GND (TIP) |
| 14 | MIC1- | C14.3 (1), C14.4 (1), C14.6 (2), C14.7 (2), C15.3 (1), C15.5 (2), C15.6 (2), C15.7 (2), U3.P$20 (MIC1N) |
| 12 | NETSTAT_5V | IC1.6 (O), R5.2 |
| 9 | PWRKEY_5V | D5.C |
| 11 | PWRSTAT_5V | IC1.3 (O), R4.2 |
| 5 | RESET_5V | D6.C |
| 10 | RI_5V | IC1.11 (O) |
| 8 | RTS_5V | D7.C |
| 6 | RXD_5V | D4.C |
| 15 | SPEAKER1+ | C11.2, C16.1, C16.2 (1), C17.1, C17.2 (1), U3.P$21 (SPK1P) |
| 16 | SPEAKER1- | C16.3 (1), C16.4 (1), C16.6 (2), C16.7 (2), C17.3 (1), C17.5 (2), C17.6 (2), C17.7 (2), U3.P$22 (SPK1N), X4.4-INNER_SLEEVE (RING1) |
| 7 | TXD_5V | IC1.8 (O) |
| 2 | VBAT | C5.1, C6.1, C7.1, CN2.2, D1.C, D3.C, JP3.2, U2.3 (VBAT), U3.P$4 (VBAT), U3.P$5 (VBAT), U3.P$6 (VBAT) |
| 4 | VCCIO | IC1.14 (VCC) |

## ADC1 · Analog signals

Measure or supply an analog signal · See pad mapping · connects to U3 SIM808

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U3-ADC1) | U3.P$23 (ADC1) |

## PWM0 · PWM control

PWM1 reaches Q1 base from U3 pin P$42.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWM1 | Q1.B, U3.P$42 (PWM1) |
