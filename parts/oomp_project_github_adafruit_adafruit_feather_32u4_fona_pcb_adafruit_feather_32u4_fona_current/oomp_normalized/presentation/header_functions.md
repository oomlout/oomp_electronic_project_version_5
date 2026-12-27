# Adafruit Feather 32u4 FONA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm SIM800H versus SIM800L and the X7 part used on the FM antenna path.

## X5 · Microphone pair

MIC2+ and MIC2- from the modem.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MIC2+ | U1.9 (MIC2P) |
| 2 | MIC2- | U1.10 (MIC2N) |

## X6 · Speaker pair

SPEAKER2+ and SPEAKER2- from the modem.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SPEAKER2+ | U1.51 (SPK2P/8Ω) |
| 2 | SPEAKER2- | U1.11 (SPK2N) |

## JP3 · Modem controls

D5, D6 and D9 reach UART_DTR, UART_RTS and UART_RXD via D1, D3 and D9. The modem TX line is separate.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 2 | IC1.19 (PD1(INT1/SDA)) |
| 11 | 3 | IC1.18 (PD0(INT0/OC0B/SCL)) |
| 10 | 5_UART_DTR | D1.C, IC1.31 (PC6(OC3A/~{OC4A})) |
| 9 | 6_UART_RTS | D3.C, IC1.27 (PD7(OC4D/ADC10/T0)) |
| 8 | 9_UART_RXD | D9.C, IC1.29 (PB5(OC1A/ADC12/~{OC4B})) |
| 7 | 10 | IC1.30 (PB6(OC1B/OC4B/ADC13)) |
| 6 | 11 | IC1.12 (PB7(OC0A/OC1C/RTS)) |
| 5 | 12 | IC1.26 (PD6(T1/ADC9/~{OC4D})) |
| 4 | 13 | IC1.32 (PC7(ICP3/CLK0/OC4A)), R7.1 |
| 2 | EN | R6.1, U2.3 (EN) |
| 1 | VBAT | C2.1, C3.1, C4.1, C5.1, D4.A, D5.C, U1.1 (VBAT), U1.42 (VBAT), U3.3 (VBAT), X1.2 |
| 3 | VBUS | C6.1, CHG0.A, D4.C, IC1.7 (VBUS), R6.2, U1.7 (VBUS), U2.1 (IN), U3.4 (VDD), X3.VBUS |

## JP1 · Feather serial I/O

MISO, MOSI, SCK and A0 through A5 reach IC1. KEY reaches the modem and SJ1.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C7.1, C8.1, C9.1, IC1.14 (VCC), IC1.24 (AVCC), IC1.33 (PE2(~{HWB})), IC1.34 (VCC1), IC1.44 (AVCC1), IC1.6 (UCAP), U2.5 (OUT) |
| 3 | 0 | IC1.20 (PD2(INT2/RXD1)) |
| 2 | 1 | IC1.21 (PD3(INT3/TXD1)) |
| 12 | A0 | IC1.36 (PF7(ADC7(TDI)) |
| 11 | A1 | IC1.37 (PF6(ADC6/TDO)) |
| 10 | A2 | IC1.38 (PF5(ADC5/TMS)) |
| 9 | A3 | IC1.39 (PF4(ADC4/TCK)) |
| 8 | A4 | IC1.40 (PF1(ADC1)) |
| 7 | A5 | IC1.41 (PF0(ADC0)) |
| 14 | AREF | C14.1, IC1.42 (AREF) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C14.2, D2.2 (A), D5.A and 61 more in the pin evidence |
| 1 | KEY | D7.C, SJ1.2 |
| 4 | MISO | IC1.11 (PB3(PDO/MISO)) |
| 5 | MOSI | IC1.10 (PB2(PDI/MOSI)) |
| 16 | RST | IC1.13 (/RESET), SW1.1 (P), SW1.3 (P1) |
| 6 | SCK | IC1.9 (PB1(SCK)) |
