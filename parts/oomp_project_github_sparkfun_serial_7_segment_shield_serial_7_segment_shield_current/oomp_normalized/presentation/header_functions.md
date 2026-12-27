# Serial 7 Segment Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial access

RX and TX reach the ATmega. JP1 adds DTR coupling to reset.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, J1.6, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) |
| 6 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, J1.6, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) |
| 1 | Net-(JP1-DTR) | C3.2 |
| 3 | RX | ATMEGA328P-AU0.30 (PD0(RXD)), JP2.1, JP3.2 |
| 2 | TX | ATMEGA328P-AU0.31 (PD1(TXD)), JP2.2 |
| 4 | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, J1.2, R1.2, R14.2, R15.2, U1.5V |

## U1 · Arduino segment display

SCL and SDA reach the display board. Check JP3 and JP4 for RX and select routing.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| GND@0 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, J1.6, JP1.5 (CTS), JP1.6 (GND) |
| GND@1 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, J1.6, JP1.5 (CTS), JP1.6 (GND) |
| GND@2 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, J1.6, JP1.5 (CTS), JP1.6 (GND) |
| D8 | Net-(JP3-Pad1) | JP3.1 |
| D12 | Net-(R12-Pad2) | R12.2 |
| D13 | Net-(R13-Pad2) | R13.2 |
| D10 | Net-(U1-*D10) | JP4.1 |
| D11 | Net-(U1-*D11) | R11.2 |
| A5 | SCL | ATMEGA328P-AU0.28 (PC5(ADC5/SCL)), R15.1 |
| A4 | SDA | ATMEGA328P-AU0.27 (PC4(ADC4/SDA)), R14.1 |
| 5V | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, J1.2, JP1.4 (VCC), R1.2, R14.2, R15.2 |
| D3 | unconnected-(U1-*D3-PadD3) | — |
| D5 | unconnected-(U1-*D5-PadD5) | — |
| D6 | unconnected-(U1-*D6-PadD6) | — |
| D9 | unconnected-(U1-*D9-PadD9) | — |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| A0 | unconnected-(U1-PadA0) | — |
| A1 | unconnected-(U1-PadA1) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D2 | unconnected-(U1-PadD2) | — |
| D4 | unconnected-(U1-PadD4) | — |
| D7 | unconnected-(U1-PadD7) | — |
| RES | unconnected-(U1-PadRES) | — |
| RX | unconnected-(U1-PadRX) | — |
| TX | unconnected-(U1-PadTX) | — |
| VIN | unconnected-(U1-PadVIN) | — |

## JP2 · Serial access

RX and TX reach the ATmega. JP1 adds DTR coupling to reset.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RX | ATMEGA328P-AU0.30 (PD0(RXD)), JP1.3 (TXO), JP3.2 |
| 2 | TX | ATMEGA328P-AU0.31 (PD1(TXD)), JP1.2 (RXI) |

## J1 · AVR programming

MOSI, MISO, SCK and RESET reach the ATmega alongside VCC and ground.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, JP1.5 (CTS), JP1.6 (GND), U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) |
| 1 | MISO | ATMEGA328P-AU0.16 (PB4(MISO)), R12.1 |
| 4 | MOSI | ATMEGA328P-AU0.15 (PB3(MOSI/OC2)), R11.1 |
| 5 | RESET | ATMEGA328P-AU0.29 (PC6(/RESET)), C3.1, R1.1 |
| 3 | SCK | ATMEGA328P-AU0.17 (PB5(SCK)), R13.1 |
| 2 | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, JP1.4 (VCC), R1.2, R14.2, R15.2, U1.5V |
