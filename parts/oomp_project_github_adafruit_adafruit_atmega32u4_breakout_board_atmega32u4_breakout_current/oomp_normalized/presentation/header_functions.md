# ATmega32u4 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## JP1 · Port and SPI

IC1 shares MISO, MOSI and SCK with ISP6. PB0, PD0 to PD7 and PE6 are exposed.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C1.1, IC1.6 (UCAP) |
| 1 | GND | BOOT0.B (S), BOOT0.B' (S1), C1.2, C2.2, C3.2, C4.2, C5.-, C6.2, C7.2, CN1.GND, IC1.15 (GND), IC1.23 (GND1) and 8 more in the pin evidence |
| 10 | MISO | IC1.11 (PB3(PDO/MISO)), ISP6.1 |
| 11 | MOSI | IC1.10 (PB2(PDI/MISO)), ISP6.4 |
| 13 | PB0 | IC1.8 (PB0(SS)) |
| 9 | PD0 | IC1.18 (PD0(INT0/OC0B)) |
| 8 | PD1 | IC1.19 (PD1(INT1/SDA)) |
| 7 | PD2 | IC1.20 (PD2(INT2/RXD1)) |
| 6 | PD3 | IC1.21 (PD3(INT3/TXD1)) |
| 5 | PD4 | IC1.25 (PD4(ICP1/ADC8)) |
| 4 | PD5 | IC1.22 (PD5(XCK/CTS)) |
| 3 | PD6 | IC1.26 (PD6(T1/OC4D/ADC9)) |
| 2 | PD7 | IC1.27 (PD7(OC4D/ADC10/T0)) |
| 14 | PE6 | IC1.1 (PE6), L0.A |
| 12 | SCK | IC1.9 (PB1(SCK)), ISP6.3 |

## JP5 · Port and reference

AREF and PF inputs reach IC1 alongside PB4 to PB7, PC6, PC7 and +5V.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C4.1, C5.+, IC1.2 (UVCC), IC1.7 (VBUS), L1.2, R3.2, SJ2.2 |
| 2 | AREF | IC1.42 (AREF) |
| 15 | GND | BOOT0.B (S), BOOT0.B' (S1), C1.2, C2.2, C3.2, C4.2, C5.-, C6.2, C7.2, CN1.GND, IC1.15 (GND), IC1.23 (GND1) and 8 more in the pin evidence |
| 14 | PB4 | IC1.28 (PB4(ADC11)) |
| 13 | PB5 | IC1.29 (PB5(OC1A/OC4B/ADC12)) |
| 12 | PB6 | IC1.30 (PB6(OC1B/OC4B/ADC13)) |
| 11 | PB7 | IC1.12 (PB7(OC0A/OC1C/RTS)) |
| 10 | PC6 | IC1.31 (PC6(OC1A)) |
| 9 | PC7 | IC1.32 (PC7(ICP3/CLK0/OC4A)) |
| 3 | PF0 | IC1.41 (PF0(ADC0)) |
| 4 | PF1 | IC1.40 (PF1(ADC1)) |
| 5 | PF4 | IC1.39 (PF4(ADC4/TCK)) |
| 6 | PF5 | IC1.38 (PF5(ADC5/TMS)) |
| 7 | PF6 | IC1.37 (PF6(ADC6/TDO)) |
| 8 | PF7 | IC1.36 (PF7(ADC7(TDI)) |

## ISP6 · AVR programming

MISO, MOSI, SCK and RST reach IC1 with VCC and ground.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BOOT0.B (S), BOOT0.B' (S1), C1.2, C2.2, C3.2, C4.2, C5.-, C6.2, C7.2, CN1.GND, IC1.15 (GND), IC1.23 (GND1) and 8 more in the pin evidence |
| 1 | MISO | IC1.11 (PB3(PDO/MISO)), JP1.10 |
| 4 | MOSI | IC1.10 (PB2(PDI/MISO)), JP1.11 |
| 5 | RST | BOOT0.A (P), BOOT0.A' (P1), IC1.13 (/RESET) |
| 3 | SCK | IC1.9 (PB1(SCK)), JP1.12 |
| 2 | VCC | C6.1, C7.1, IC1.14 (VCC), IC1.24 (AVCC), IC1.34 (VCC1), IC1.44 (AVCC1), R4.2, SJ2.1 |
