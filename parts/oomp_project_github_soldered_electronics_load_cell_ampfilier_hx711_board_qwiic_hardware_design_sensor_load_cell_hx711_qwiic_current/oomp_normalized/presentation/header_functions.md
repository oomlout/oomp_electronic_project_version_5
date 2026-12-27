# HX711 Load Cell qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · Load cell channel B

The two contacts reach HX711 INPB+ and INNB- directly.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U1-INNB-) | U1.9 (INNB-) |
| 2 | Net-(U1-INPB+) | U1.10 (INPB+) |

## K1 · Load cell channel A

The bridge pair reaches HX711 via R1 and R2. Excitation is fed through R7. Ground contacts provide return.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C3.1, C5.1, C6.1, C7.2, K3.4 (GND), K3.5 (SHIELD), K4.3 (GND), K5.4 (GND), K5.5 (SHIELD), K6.2 and 7 more in the pin evidence |
| 4 | GND | C1.1, C2.1, C3.1, C5.1, C6.1, C7.2, K3.4 (GND), K3.5 (SHIELD), K4.3 (GND), K5.4 (GND), K5.5 (SHIELD), K6.2 and 7 more in the pin evidence |
| 5 | Net-(C1-Pad2) | C1.2, C2.2, R7.2 |
| 2 | Net-(K1-Pad2) | R2.2 |
| 3 | Net-(K1-Pad3) | R1.2 |

## K4 · UPDI programming

Exposes 3V3, GND, UPDI · connects to U2 ATTINY404-SSNR

[Highlight B11](functional_blocks.html#B11) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | C5.2, C6.2, C7.1, K3.3 (3V3), K5.3 (3V3), Q1.2 (E), R5.2, R6.2, U1.1 (VSUP), U1.16 (DVDD), U2.1 (VDD) |
| 3 | GND | C1.1, C2.1, C3.1, C5.1, C6.1, C7.2, K1.1, K1.4, K3.4 (GND), K3.5 (SHIELD), K5.4 (GND), K5.5 (SHIELD) and 8 more in the pin evidence |
| 2 | UPDI | U2.10 (UPDI) |
