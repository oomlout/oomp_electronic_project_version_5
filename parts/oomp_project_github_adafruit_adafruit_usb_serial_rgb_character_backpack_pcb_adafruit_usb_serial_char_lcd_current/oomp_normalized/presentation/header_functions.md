# Adafruit USB Serial Char LCD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC2 AT90USB162 against the ATMEGA32U2 device mapping.

## USB0 · USB data

Access the USB data pair · Exposes D+, D-, GND, VBUS · connects to CN1 miniB / R2 22

[Highlight B2](functional_blocks.html#B2) · Physical role `communication/usb_filter`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D+ | CN1.D+, R2.1 |
| 2 | D- | CN1.D-, R1.1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN1.GND, CN3.2, IC2.13 (PD7(INT7/HWB/AIN6/T0)), IC2.28 (UGND), IC2.3 (GND), ISP6.6, JP1.1 and 5 more in the pin evidence |
| 1 | VBUS | CN1.VBUS, CN3.1, F1.2 |
| 5 | unconnected-(USB0-Pad5) | — |

## JP1 · Control and status

Use the control or status pins · Exposes +5V, BLUE, CONTRAST, DB4, DB5, DB6, DB7 and more · connects to IC2 AT90USB162 / T3 MMBT222

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +5V | C4.1, C5.1, F1.1, IC2.31 (UVCC), IC2.32 (AVCC), IC2.4 (VCC), ISP6.2, R3.2, U$1.1 |
| 2 | +5V | C4.1, C5.1, F1.1, IC2.31 (UVCC), IC2.32 (AVCC), IC2.4 (VCC), ISP6.2, R3.2, U$1.1 |
| 18 | BLUE | T3.C |
| 3 | CONTRAST | IC2.21 (PB7(OC0A/OC1C/PCINT7)) |
| 11 | DB4 | IC2.7 (PD1(INT1/AIN0)) |
| 12 | DB5 | IC2.10 (PD4(INT5/AIN3)) |
| 13 | DB6 | IC2.11 (PD5(XCK/AIN4/PCINT12)) |
| 14 | DB7 | IC2.12 (PD6(INT6/AIN5/RTS)) |
| 6 | EN | IC2.20 (PB6(PCINT6)) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN1.GND, CN3.2, IC2.13 (PD7(INT7/HWB/AIN6/T0)), IC2.28 (UGND), IC2.3 (GND), ISP6.6, LED0.C and 5 more in the pin evidence |
| 17 | GREEN | T2.C |
| 16 | RED | T1.C |
| 4 | RS | IC2.18 (PB4(T1/PCINT4)) |
| 5 | RW | IC2.19 (PB5(PCINT5)) |
| 7 | DB0 | — |
| 8 | DB1 | — |
| 9 | DB2 | — |
| 10 | DB3 | — |

## U$1 · UART serial

Connect serial transmit and receive lines · Exposes +3V3, +5V, GND, PB0, PC2, PC4, PC7 and more · connects to IC2 AT90USB162 / ISP6 PINHD-2X3THM

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, IC2.27 (UCAP) |
| 1 | +5V | C4.1, C5.1, F1.1, IC2.31 (UVCC), IC2.32 (AVCC), IC2.4 (VCC), ISP6.2, JP1.15, JP1.2, R3.2 |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN1.GND, CN3.2, IC2.13 (PD7(INT7/HWB/AIN6/T0)), IC2.28 (UGND), IC2.3 (GND), ISP6.6, JP1.1 and 5 more in the pin evidence |
| 7 | PB0 | IC2.14 (PB0(SS/PCINT0)) |
| 8 | PC2 | IC2.5 (PC2(AIN2/PCIN11)) |
| 9 | PC4 | IC2.26 (PC4(PCINT10)) |
| 10 | PC7 | IC2.22 (PC7(ICP1/INT4/CLKO)) |
| 4 | RST | IC2.24 (/RESET(PC1)), ISP6.5 |
| 5 | RX | CN3.3, IC2.8 (PD2(INT2/AIN1/RXD1)) |
| 6 | TX | IC2.9 (PD3(INT3/TXD1)) |
