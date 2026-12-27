# HX711 Load Cell · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · Load cell channel B

Pins 1 and 2 connect directly to HX711 INNB- and INPB+ respectively.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U1-INNB-) | U1.9 (INNB-) |
| 2 | Net-(U1-INPB+) | U1.10 (INPB+) |

## K3 · HX711 clock and data

Pins 1 and 2 reach HX711 PD_SCK and DOUT. Pins 3 and 4 carry VCC and GND. This pair alone does not establish SPI.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.1, C2.1, C3.1, C5.1, C6.1, K1.1, K1.4, R4.1, U1.14 (XI), U1.15 (RATE), U1.5 (AGND) |
| 2 | Net-(U1-DOUT) | U1.12 (DOUT) |
| 1 | Net-(U1-PD_SCK) | U1.11 (PD_SCK) |
| 3 | VCC | C5.2, C6.2, Q1.2 (E), U1.1 (VSUP), U1.16 (DVDD) |

## K1 · Load cell channel A

Pins 2 and 3 feed HX711 INPA+ and INNA- through R2 and R1. Pin 5 receives filtered excitation via R5. Pins 1 and 4 are grounded.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C3.1, C5.1, C6.1, K3.4, R4.1, U1.14 (XI), U1.15 (RATE), U1.5 (AGND) |
| 4 | GND | C1.1, C2.1, C3.1, C5.1, C6.1, K3.4, R4.1, U1.14 (XI), U1.15 (RATE), U1.5 (AGND) |
| 5 | Net-(C1-Pad2) | C1.2, C2.2, R5.2 |
| 2 | Net-(K1-Pad2) | R2.2 |
| 3 | Net-(K1-Pad3) | R1.2 |
