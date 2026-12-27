# Rotary Encoder easyC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · UPDI programming

Exposes 3V3, GND, UPDI · connects to U2 ATTINY404-SSNR

[Highlight B6](functional_blocks.html#B6) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | C4.1, K1.3 (3V3), K3.3 (3V3), R3.2, R4.2, R5.2, R7.2, R8.2, U2.1 (VDD) |
| 3 | GND | C1.1, C2.1, C3.1, C4.2, K1.4 (GND), K1.5 (SHIELD), K3.4 (GND), K3.5 (SHIELD), K4.2, K4.4, K4.6, U1.2 (C) and 3 more in the pin evidence |
| 2 | UPDI | U2.10 (UPDI) |
