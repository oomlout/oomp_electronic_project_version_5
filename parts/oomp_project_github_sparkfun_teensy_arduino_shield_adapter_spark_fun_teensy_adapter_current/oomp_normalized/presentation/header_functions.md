# Spark Fun Teensy Adapter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Teensy I/O

AREF and ground reach JP11.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AREF | JP11.AREF |
| 1 | GND | BAT1.GND (-), C1.2 (-), JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND), JP11.AGND and 3 more in the pin evidence |

## JP6 · Teensy I/O

A8 and A9 reach JP11.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A8 | JP11.22 (A8/22*) |
| 1 | A9 | JP11.23 (A9/23*) |

## JP7 · Teensy I/O

A10 and A11 reach JP11.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A10 | JP11.A10 |
| 2 | A11 | JP11.A11 |

## JP8 · Teensy I/O

A14/DAC and PROG reach JP11.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A14/DAC | JP11.A14/DAC |
| 1 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP9.6, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND), JP11.AGND, JP11.GND and 2 more in the pin evidence |
| 4 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP9.6, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND), JP11.AGND, JP11.GND and 2 more in the pin evidence |
| 3 | PROG | JP11.PROG |

## JP10 · Arduino bus

SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | JP3.2, JP4.2, JP11.3.3V |
| 5V | 5V | JP11.VIN, U1.OUT |
| A0 | A0 | JP11.14 (A0/14) |
| A1 | A1 | JP11.15 (A1/15) |
| A2 | A2 | JP11.16 (A2/16) |
| A3 | A3 | JP11.17 (A3/17) |
| A4 | A4 | SJ1.2 |
| A5 | A5 | SJ2.2 |
| D10 | CS | JP11.10 (10*/TX2/CS) |
| D2 | D2 | JP11.2 |
| D3 | D3 | JP11.3 (3*) |
| D4 | D4 | JP11.4 (4*) |
| D5 | D5 | JP11.5 (5*) |
| D6 | D6 | JP11.6 (6*) |
| D7 | D7 | JP11.7 (7/RX3) |
| D8 | D8 | JP11.8 (8/TX3) |
| D9 | D9 | JP11.9 (9*/RX2) |
| GND@0 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP11.AGND, JP11.GND, JP11.GND1 and 1 more in the pin evidence |
| GND@1 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP11.AGND, JP11.GND, JP11.GND1 and 1 more in the pin evidence |
| GND@2 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP11.AGND, JP11.GND, JP11.GND1 and 1 more in the pin evidence |
| AREF | HV_AREF | — |
| D12 | MISO | JP9.1, JP11.12 (12/DIN) |
| D11 | MOSI | JP9.4, JP11.11 (11/DOUT) |
| RES | RESET | JP9.5 |
| RX | RX | JP11.0 (0/RX1) |
| D13 | SCK | JP9.3, JP11.13 (13/SCK) |
| SCL | SCL | JP11.19 (A5/19/SCL0), SJ2.3 |
| SDA | SDA | JP11.18 (A4/18/SDA0), SJ1.3 |
| TX | TX | JP11.1 (1/TX1) |
| VIN | VRAW | C1.1 (+), JP2.PWR, U1.IN |
| IOREF | unconnected-(JP10-PadIOREF) | — |

## JP9 · ISP header

MISO, MOSI, SCK and RESET share the host. Check JP4 before powering.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND), JP11.AGND and 3 more in the pin evidence |
| 1 | MISO | JP10.D12, JP11.12 (12/DIN) |
| 4 | MOSI | JP10.D11 (*D11), JP11.11 (11/DOUT) |
| 2 | Net-(JP4-Pad1) | JP4.1 |
| 5 | RESET | JP10.RES |
| 3 | SCK | JP10.D13, JP11.13 (13/SCK) |

## JP11 · Teensy bus

SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header/teensy`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | JP3.2, JP4.2, JP10.3.3V |
| VIN | 5V | JP10.5V, U1.OUT |
| 14 | A0 | JP10.A0 |
| 15 | A1 | JP10.A1 |
| 16 | A2 | JP10.A2 |
| 17 | A3 | JP10.A3 |
| 20 | A6 | SJ1.1 |
| 21 | A7 | SJ2.1 |
| 22 | A8 | JP6.2 |
| 23 | A9 | JP6.1 |
| A10 | A10 | JP7.1 |
| A11 | A11 | JP7.2 |
| A14/DAC | A14/DAC | JP8.2 |
| AREF | AREF | JP1.2 |
| 10 | CS | JP10.D10 (*D10) |
| 2 | D2 | JP10.D2 |
| 3 | D3 | JP10.D3 (*D3) |
| 4 | D4 | JP10.D4 |
| 5 | D5 | JP10.D5 (*D5) |
| 6 | D6 | JP10.D6 (*D6) |
| 7 | D7 | JP10.D7 |
| 8 | D8 | JP10.D8 |
| 9 | D9 | JP10.D9 (*D9) |
| AGND | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND) and 1 more in the pin evidence |
| GND | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND) and 1 more in the pin evidence |
| GND1 | GND | BAT1.GND (-), C1.2 (-), JP1.1, JP2.GND, JP2.GNDBREAK, JP3.1, JP8.1, JP8.4, JP9.6, JP10.GND@0 (GND), JP10.GND@1 (GND), JP10.GND@2 (GND) and 1 more in the pin evidence |
| 12 | MISO | JP9.1, JP10.D12 |
| 11 | MOSI | JP9.4, JP10.D11 (*D11) |
| PROG | PROG | JP8.3 |
| VBAT | RTC_BATT | BAT1.VCC@1 (+) |
| 0 | RX | JP10.RX |
| 13 | SCK | JP9.3, JP10.D13 |
| 19 | SCL | JP10.SCL, SJ2.3 |
| 18 | SDA | JP10.SDA, SJ1.3 |
| 1 | TX | JP10.TX |
| VUSB | VUSB | — |
| 3V | unconnected-(JP11-Pad3V) | — |
