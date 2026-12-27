# Adafruit Bluefruit LE Micro · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access

Access the synchronous serial bus · Exposes +3V3, 0, 1, A0, A1, A2, A3 and more · connects to IC1 ATMEGA32U4-AU / U1 MBT40

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C2.1, C7.1, C8.1, C9.1, C15.1, IC1.14 (VCC), IC1.24 (AVCC), IC1.33 (PE2(HWB)), IC1.34 (VCC1), IC1.44 (AVCC1), IC1.6 (UCAP), R6.2 and 3 more in the pin evidence |
| 3 | 0 | IC1.20 (PD2(INT2/RXD1)) |
| 2 | 1 | IC1.21 (PD3(INT3/TXD1)) |
| 12 | A0 | IC1.36 (PF7(ADC7(TDI)) |
| 11 | A1 | IC1.37 (PF6(ADC6/TDO)) |
| 10 | A2 | IC1.38 (PF5(ADC5/TMS)) |
| 9 | A3 | IC1.39 (PF4(ADC4/TCK)) |
| 8 | A4 | IC1.40 (PF1(ADC1)) |
| 7 | A5 | IC1.41 (PF0(ADC0)) |
| 14 | AREF | C14.1, IC1.42 (AREF) |
| 1 | DFU | U1.24 (P0.07) |
| 13 | GND | C2.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, D1.C, D2.C, IC1.15 (GND), IC1.23 (GND1) and 25 more in the pin evidence |
| 4 | MISO | IC1.11 (PB3(PDO/MISO)), U1.5 (P0.22) |
| 5 | MOSI | IC1.10 (PB2(PDI/MISO)), U1.6 (P0.23) |
| 16 | RST | IC1.13 (/RESET), SW1.1 (P), SW1.3 (P1) |
| 6 | SCK | IC1.9 (PB1(SCK)), U1.4 (P0.21) |

## JP3 · Control and status

Use the control or status pins · Exposes 2, 3, 4_SWDIO/RST, 5, 6, 7_BLE_IRQ, 8_BLE_CS and more · connects to IC1 ATMEGA32U4-AU / U1 MBT40

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 2 | IC1.19 (PD1(INT1/SDA)) |
| 14 | 3 | IC1.18 (PD0(INT0/OC0B)) |
| 13 | 4_SWDIO/RST | IC1.25 (PD4(ICP1/ADC8)), TP2.P$1, U1.35 (SWDIO/NRESET) |
| 12 | 5 | IC1.31 (PC6(OC1A)) |
| 11 | 6 | IC1.27 (PD7(OC4D/ADC10/T0)) |
| 10 | 7_BLE_IRQ | IC1.1 (PE6), U1.8 (P0.25) |
| 9 | 8_BLE_CS | IC1.28 (PB4(ADC11)), U1.7 (P0.24) |
| 8 | 9 | IC1.29 (PB5(OC1A/OC4B/ADC12)) |
| 7 | 10 | IC1.30 (PB6(OC1B/OC4B/ADC13)) |
| 6 | 11 | IC1.12 (PB7(OC0A/OC1C/RTS)) |
| 5 | 12 | IC1.26 (PD6(T1/OC4D/ADC9)) |
| 4 | 13 | IC1.32 (PC7(ICP3/CLK0/OC4A)), R7.1 |
| 16 | GND | C2.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, D1.C, D2.C, IC1.15 (GND), IC1.23 (GND1) and 24 more in the pin evidence |
| 2 | GND | C2.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, D1.C, D2.C, IC1.15 (GND), IC1.23 (GND1) and 24 more in the pin evidence |
| 1 | VBAT | D4.A, X1.2 |
| 3 | VBUS | C10.1, D3.A, IC1.2 (UVCC), IC1.7 (VBUS), X3.VBUS |
