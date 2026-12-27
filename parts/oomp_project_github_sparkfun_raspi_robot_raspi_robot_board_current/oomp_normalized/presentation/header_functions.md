# Raspi Robot Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP8 · Host serial

TX reaches JP9 directly. Pin 2 reaches RX via 270 ohms and GND via 470 ohms. Pin 3 is VCC.

[Highlight B3](functional_blocks.html#B3) · Physical role `communication/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2 (-), C2.2 (-), C3.2, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2), IC2.GND, IC3.7 (GND), J1.GND, J1.GNDBREAK, JP3.1 and 4 more in the pin evidence |
| 2 | N$18 | R5.P$1 (1), R6.P$2 (2) |
| 1 | TX | JP9.8 |
| 3 | VCC | C1.1 (+), C3.1, IC1.16 (VCC1), IC2.OUT, IC3.14 (VCC), JP5.2, JP6.2, JP9.2, R1.P$2 (2), R2.P$2 (2), R7.P$1 (1), R8.P$2 (2) |

## JP7 · Host I²C

SDA and SCL reach JP9 pins 3 and 5. Pins 1 and 4 are 3.3V and ground.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP9.1, R3.P$1 (1), R4.P$1 (1) |
| 4 | GND | C1.2 (-), C2.2 (-), C3.2, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2), IC2.GND, IC3.7 (GND), J1.GND, J1.GNDBREAK, JP3.1 and 4 more in the pin evidence |
| 3 | SCL | JP9.5 |
| 2 | SDA | JP9.3 |

## JP5 · Inverter output 1

IC3 gate C output reaches pin 1. Pin 2 carries VCC.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$13 | IC3.6 (O) |
| 2 | VCC | C1.1 (+), C3.1, IC1.16 (VCC1), IC2.OUT, IC3.14 (VCC), JP6.2, JP8.3, JP9.2, R1.P$2 (2), R2.P$2 (2), R7.P$1 (1), R8.P$2 (2) |

## JP6 · Inverter output 2

IC3 gate D output reaches pin 1. Pin 2 carries VCC.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$14 | IC3.8 (O) |
| 2 | VCC | C1.1 (+), C3.1, IC1.16 (VCC1), IC2.OUT, IC3.14 (VCC), JP5.2, JP8.3, JP9.2, R1.P$2 (2), R2.P$2 (2), R7.P$1 (1), R8.P$2 (2) |

## JP9 · Robot host

SDA/SCL, TX/RX, switch and LED lines, C/D, bridge enables and 1A/3A reach the host. VCC differs from 3.3V.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 1-2EN | IC1.1 (1-2EN) |
| 7 | 1A | IC1.2 (1A), IC3.13 (I) |
| 19 | 3-4EN | IC1.9 (3-4EN) |
| 1 | 3.3V | JP7.1, R3.P$1 (1), R4.P$1 (1) |
| 22 | 3A | IC1.10 (3A), IC3.11 (I) |
| 15 | C | IC3.5 (I) |
| 13 | D | IC3.9 (I) |
| 6 | GND | C1.2 (-), C2.2 (-), C3.2, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2), IC2.GND, IC3.7 (GND), J1.GND, J1.GNDBREAK, JP3.1 and 4 more in the pin evidence |
| 26 | LED1 | IC3.1 (I) |
| 24 | LED2 | IC3.3 (I) |
| 10 | RX | R5.P$2 (2) |
| 5 | SCL | JP7.3 |
| 3 | SDA | JP7.2 |
| 23 | SW1 | JP3.2, R3.P$2 (2) |
| 21 | SW2 | JP4.2, R4.P$2 (2) |
| 8 | TX | JP8.1 |
| 2 | VCC | C1.1 (+), C3.1, IC1.16 (VCC1), IC2.OUT, IC3.14 (VCC), JP5.2, JP6.2, JP8.3, R1.P$2 (2), R2.P$2 (2), R7.P$1 (1), R8.P$2 (2) |
| 4 | unconnected-(JP9-Pad4) | — |
| 9 | unconnected-(JP9-Pad9) | — |
| 12 | unconnected-(JP9-Pad12) | — |
| 14 | unconnected-(JP9-Pad14) | — |
| 16 | unconnected-(JP9-Pad16) | — |
| 17 | unconnected-(JP9-Pad17) | — |
| 18 | unconnected-(JP9-Pad18) | — |
| 20 | unconnected-(JP9-Pad20) | — |
| 25 | unconnected-(JP9-Pad25) | — |

## JP3 · Switch 1

SW1 reaches JP9 and a 1k pull to 3.3V via R3. Pin 1 is ground.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2 (-), C2.2 (-), C3.2, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2), IC2.GND, IC3.7 (GND), J1.GND, J1.GNDBREAK, JP4.1 and 4 more in the pin evidence |
| 2 | SW1 | JP9.23, R3.P$2 (2) |

## JP4 · Switch 2

SW2 reaches JP9 and a 1k pull to 3.3V via R4. Pin 1 is ground.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2 (-), C2.2 (-), C3.2, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2), IC2.GND, IC3.7 (GND), J1.GND, J1.GNDBREAK, JP3.1 and 4 more in the pin evidence |
| 2 | SW2 | JP9.21, R4.P$2 (2) |
