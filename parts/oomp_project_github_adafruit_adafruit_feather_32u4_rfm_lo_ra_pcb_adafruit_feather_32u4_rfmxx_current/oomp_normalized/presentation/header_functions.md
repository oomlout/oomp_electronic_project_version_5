# Adafruit Feather 32u4 RFMxx · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## ANT0 · Antenna feed

Exposes ANT · connects to U4 RFM69HCW_SMT / X2 uFL

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/antenna`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | U4.1P (ANT), X2.3 (SIGNAL) |

## JP3 · Control and status

Use the control or status pins · Exposes 2, 3, 5, 6, 9, 10, 11 and more · connects to IC1 ATMEGA32U4-MU / R3 100k

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 2 | IC1.19 (PD1(INT1/SDA)) |
| 11 | 3 | IC1.18 (PD0(INT0/OC0B/SCL)) |
| 10 | 5 | IC1.31 (PC6(OC3A/~{OC4A})) |
| 9 | 6 | IC1.27 (PD7(OC4D/ADC10/T0)) |
| 8 | 9 | IC1.29 (PB5(OC1A/ADC12/~{OC4B})), R3.2, R6.1 |
| 7 | 10 | IC1.30 (PB6(OC1B/OC4B/ADC13)) |
| 6 | 11 | IC1.12 (PB7(OC0A/OC1C/RTS)) |
| 5 | 12 | IC1.26 (PD6(T1/ADC9/~{OC4D})) |
| 4 | 13 | IC1.32 (PC7(ICP3/CLK0/OC4A)), R7.1 |
| 2 | EN | R9.2, U2.3 (EN) |
| 1 | VBAT | C3.1, D4.A, R3.1, U3.3 (VBAT), X1.2 |
| 3 | VBUS | C6.1, CHG0.A, D4.C, IC1.7 (VBUS), R9.1, U2.1 (IN), U3.4 (VDD), X3.VBUS |

## JP1 · SPI access

Access the synchronous serial bus · Exposes +3V3, 0, 1, A0, A1, A2, A3 and more · connects to IC1 ATMEGA32U4-MU / U4 RFM69HCW_SMT

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C1.1, C7.1, C8.1, C9.1, IC1.14 (VCC), IC1.24 (AVCC), IC1.33 (PE2(~{HWB})), IC1.34 (VCC1), IC1.44 (AVCC1), IC1.6 (UCAP), R1.2, U2.5 (OUT) and 1 more in the pin evidence |
| 3 | 0 | IC1.20 (PD2(INT2/RXD1)) |
| 2 | 1 | IC1.21 (PD3(INT3/TXD1)) |
| 12 | A0 | IC1.36 (PF7(ADC7(TDI)) |
| 11 | A1 | IC1.37 (PF6(ADC6/TDO)) |
| 10 | A2 | IC1.38 (PF5(ADC5/TMS)) |
| 9 | A3 | IC1.39 (PF4(ADC4/TCK)) |
| 8 | A4 | IC1.40 (PF1(ADC1)) |
| 7 | A5 | IC1.41 (PF0(ADC0)) |
| 14 | AREF | C14.1, IC1.42 (AREF) |
| 1 | DIO1 | U4.7P (DIO1) |
| 13 | GND | C1.2, C3.2, C6.2, C7.2, C8.2, C9.2, C14.2, IC1.15 (GND), IC1.23 (GND1), IC1.35 (GND2), IC1.43 (GND3), IC1.5 (UGND) and 21 more in the pin evidence |
| 4 | MISO | IC1.11 (PB3(PDO/MISO)), U4.10P (MISO) |
| 5 | MOSI | IC1.10 (PB2(PDI/MOSI)), U4.11P (MOSI) |
| 16 | RST | IC1.13 (/RESET), SW1.1 (P), SW1.3 (P1) |
| 6 | SCK | IC1.9 (PB1(SCK)), U4.12P (SCK) |

## JP4 · Radio digital I/O

Access DIO2 and DIO3 on the RFM69HCW.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DIO2 | U4.8P (DIO2) |
| 1 | DIO3 | U4.3P (DIO3) |
