# Bare Bones Arduino · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Analog signals + Digital I/O

Exposes GND, VCC · connects to U1 ATMEGA328P_PDIP

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | GND | C1.2, J1.GND, J1.GNDBREAK, J2.6, JP2.6 (GND), R2.P$1 (1), R3.P$1 (1), R4.P$1 (1), U1.22 (GND), U1.8 (GND) |
| 2 | Net-(U1-PC0(ADC0)) | U1.23 (PC0(ADC0)) |
| 3 | Net-(U1-PC1(ADC1)) | U1.24 (PC1(ADC1)) |
| 4 | Net-(U1-PC2(ADC2)) | U1.25 (PC2(ADC2)) |
| 5 | Net-(U1-PC3(ADC3)) | U1.26 (PC3(ADC3)) |
| 6 | Net-(U1-PC4(ADC4/SDA)) | U1.27 (PC4(ADC4/SDA)) |
| 7 | Net-(U1-PC5(ADC5/SCL)) | U1.28 (PC5(ADC5/SCL)) |
| 1 | VCC | C1.1, J1.PWR, J2.2, JP2.4 (VCC), R1.P$2 (2), U1.20 (AVCC), U1.7 (VCC) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes CTS, DTR, GND, RX, TX, VCC · connects to U1 ATMEGA328P_PDIP / C2 CAPPTH

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CTS | — |
| 1 | DTR | C2.1 |
| 6 | GND | C1.2, J1.GND, J1.GNDBREAK, J2.6, JP1.8, R2.P$1 (1), R3.P$1 (1), R4.P$1 (1), U1.22 (GND), U1.8 (GND) |
| 3 | RX | U1.2 (PD0(RXD)) |
| 2 | TX | U1.3 (PD1(TXD)) |
| 4 | VCC | C1.1, J1.PWR, J2.2, JP1.1, R1.P$2 (2), U1.20 (AVCC), U1.7 (VCC) |
