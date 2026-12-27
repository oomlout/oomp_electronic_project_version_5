# Itsy Bitsy 32u4 3 V · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC2 74HCT1G125 against AHC symbol before relying on logic compatibility.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes D0, D1, D5_OUT, D7, D9, D10, D11 and more · connects to IC1 ATMEGA32U4-MU / IC2 74HCT1G125DBV

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | D0 | IC1.20 (PD2(INT2/RXD1)) |
| 13 | D1 | IC1.21 (PD3(INT3/TXD1)) |
| 10 | D5_OUT | IC2.4 (O) |
| 9 | D7 | IC1.1 (PE6(INT.6/AIN0)) |
| 8 | D9 | IC1.29 (PB5(OC1A/ADC12/~{OC4B})) |
| 7 | D10 | IC1.30 (PB6(OC1B/OC4B/ADC13)) |
| 6 | D11 | IC1.12 (PB7(OC0A/OC1C/RTS)) |
| 5 | D12 | IC1.26 (PD6(T1/ADC9/~{OC4D})) |
| 4 | D13 | IC1.32 (PC7(ICP3/CLK0/OC4A)), R7.1 |
| 2 | GND | C6.2, C7.2, C8.2, C9.2, C14.2, IC1.15 (GND), IC1.23 (GND1), IC1.35 (GND2), IC1.43 (GND3), IC1.5 (UGND), IC2.1 (OE), IC2.3 (GND) and 14 more in the pin evidence |
| 11 | SCL | IC1.18 (PD0(INT0/OC0B/SCL)) |
| 12 | SDA | IC1.19 (PD1(INT1/SDA)) |
| 1 | VBAT | D4.A |
| 3 | VBUS | D1.A, IC1.7 (VBUS), X3.VBUS |

## JP4 · SPI access

Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to IC1 ATMEGA32U4-MU / SW1 SPST_TACT-KMR2

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | +3V3 | C7.1, C8.1, C9.1, IC1.14 (VCC), IC1.24 (AVCC), IC1.33 (PE2(~{HWB})), IC1.34 (VCC1), IC1.44 (AVCC1), IC1.6 (UCAP), U2.5 (OUT) |
| 10 | A0 | IC1.36 (PF7(ADC7(TDI)) |
| 9 | A1 | IC1.37 (PF6(ADC6/TDO)) |
| 8 | A2 | IC1.38 (PF5(ADC5/TMS)) |
| 7 | A3 | IC1.39 (PF4(ADC4/TCK)) |
| 6 | A4 | IC1.40 (PF1(ADC1)) |
| 5 | A5 | IC1.41 (PF0(ADC0)) |
| 12 | AREF | C14.1, IC1.42 (AREF) |
| 1 | GND | C6.2, C7.2, C8.2, C9.2, C14.2, IC1.15 (GND), IC1.23 (GND1), IC1.35 (GND2), IC1.43 (GND3), IC1.5 (UGND), IC2.1 (OE), IC2.3 (GND) and 14 more in the pin evidence |
| 2 | MISO | IC1.11 (PB3(PDO/MISO)) |
| 3 | MOSI | IC1.10 (PB2(PDI/MOSI)) |
| 14 | RST | IC1.13 (/RESET), SW1.1 (P), SW1.3 (P1) |
| 4 | SCK | IC1.9 (PB1(SCK)) |
| 11 | VMAX | C6.1, D1.C, D4.C, IC2.5 (VCC), R9.1, U2.1 (IN) |

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes D4, D6, D8, EN, GND · connects to IC1 ATMEGA32U4-MU / U2 AP2112K

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D4 | IC1.25 (PD4(ICP1/ADC8)) |
| 2 | D6 | IC1.27 (PD7(OC4D/ADC10/T0)) |
| 3 | D8 | IC1.28 (PB4(ADC11)) |
| 5 | EN | R9.2, U2.3 (EN) |
| 4 | GND | C6.2, C7.2, C8.2, C9.2, C14.2, IC1.15 (GND), IC1.23 (GND1), IC1.35 (GND2), IC1.43 (GND3), IC1.5 (UGND), IC2.1 (OE), IC2.3 (GND) and 14 more in the pin evidence |
