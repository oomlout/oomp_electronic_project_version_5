# Adafruit FONA 800 GSM Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U1 SIM800H versus SIM800L before selecting the assembled module.

## JP3 · Buzzer output

VBAT and the Q1 switched return with D3 across the pair.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(D3-PadA) | D3.A, Q1.C |
| 2 | VBAT | C5.1, C6.1, C7.1, CN2.2, D1.C, D3.C, JP1.12, U1.1 (VBAT), U1.42 (VBAT), U2.3 (VBAT) |

## JP2 · Microphone pair

MIC2+ and MIC2- connect directly to U1. The jack uses MIC1+.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MIC2+ | C14.1, C14.2 (1), C15.1, C15.2 (1), U1.9 (MIC2P) |
| 2 | MIC2- | C14.3 (1), C14.4 (1), C14.6 (2), C14.7 (2), C15.3 (1), C15.5 (2), C15.6 (2), C15.7 (2), U1.10 (MIC2N) |

## JP1 · Cellular control

TXD, RI and status use IC1. RXD uses D4. Speaker pair 2 reaches U1. VBAT and VCCIO are separate.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C9.2, C10.1, C14.5 (2), C14.8 (2), C15.4 (1) and 65 more in the pin evidence |
| 2 | NETSTAT_5V | IC1.11 (O), R5.2 |
| 6 | PWRKEY_5V | D5.C |
| 7 | PWRSTAT_5V | IC1.3 (O), R4.2 |
| 8 | RESET_5V | D6.C |
| 5 | RI_5V | IC1.6 (O) |
| 3 | RXD_5V | D4.C |
| 10 | SPEAKER2+ | C16.1, C16.2 (1), C17.1, C17.2 (1), U1.51 (SPK2P/8Ω) |
| 9 | SPEAKER2- | C16.3 (1), C16.4 (1), C16.6 (2), C16.7 (2), C17.3 (1), C17.5 (2), C17.6 (2), C17.7 (2), U1.11 (SPK2N) |
| 4 | TXD_5V | IC1.8 (O) |
| 12 | VBAT | C5.1, C6.1, C7.1, CN2.2, D1.C, D3.C, JP3.2, U1.1 (VBAT), U1.42 (VBAT), U2.3 (VBAT) |
| 1 | VCCIO | IC1.14 (VCC) |

## ADC0 · ADC access

ADC goes directly to U1.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADC | U1.50 (ADC) |

## PWM0 · Buzzer control

PWM from U1 also drives Q1.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWM | Q1.B, U1.26 (PWM) |

## VBUS0 · USB supply

+5V shares X2 and the charger input. U1 VBUS uses a separate net.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, CHRG0.A, U2.4 (VDD), X2.VBUS |
