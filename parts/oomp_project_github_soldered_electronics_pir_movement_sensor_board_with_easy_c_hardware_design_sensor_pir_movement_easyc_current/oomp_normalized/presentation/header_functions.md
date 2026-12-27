# PIR Movement Sensor easyC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · UPDI programming

Exposes 3V3, GND, UPDI · connects to U3 ATTINY404-SSNR

[Highlight B6](functional_blocks.html#B6) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | C3.1, K1.3 (3V3), K3.3 (3V3), U2.1 (VDD), U3.1 (VDD) |
| 3 | GND | C3.2, D1.2 (K), K1.4 (GND), K1.5 (SHIELD), K3.4 (GND), K3.5 (SHIELD), K4.2, K4.4, K4.6, U2.3 (VSS), U3.14 (GND) |
| 2 | UPDI | U3.10 (UPDI) |
