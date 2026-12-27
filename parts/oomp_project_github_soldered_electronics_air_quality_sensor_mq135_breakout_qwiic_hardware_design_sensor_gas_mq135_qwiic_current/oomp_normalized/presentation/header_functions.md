# MQ135 Breakout qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · UPDI programming

Exposes 5V, GND, UPDI · connects to U4 ATTINY404-SSNR

[Highlight B7](functional_blocks.html#B7) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.2, C2.2, C4.1, JP1.2, U1.1 (A), U1.2 (H), U1.3 (A), U3.4 (VOUT), U4.1 (VDD) |
| 3 | GND | C1.1, C2.1, C3.1, C4.2, D1.2 (K), K1.4 (GND), K1.5 (SHIELD), K3.4 (GND), K3.5 (SHIELD), K4.2, K4.4, K4.6 and 4 more in the pin evidence |
| 2 | UPDI | U4.10 (UPDI) |
