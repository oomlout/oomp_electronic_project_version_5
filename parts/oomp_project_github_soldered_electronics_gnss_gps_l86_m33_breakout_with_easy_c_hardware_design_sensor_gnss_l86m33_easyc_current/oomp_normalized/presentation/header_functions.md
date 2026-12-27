# L86-M33 GNSS easyC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K6 · UPDI programming

Exposes 3V3, GND, UPDI · connects to U5 ATTINY1604-SSNR

[Highlight B16](functional_blocks.html#B16) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | C2.2, C3.2, C5.1, D1.1 (A), JP2.1, K5.3 (3V3), K7.3 (3V3), R4.2, R7.2, U2.4 (VCC), U5.1 (VDD) |
| 3 | GND | C2.1, C3.1, C5.2, D3.2 (K), D4.2 (K), K1.2 (GND), K3.2-, K5.4 (GND), K5.5 (SHIELD), K7.4 (GND), K7.5 (SHIELD), K8.2 and 8 more in the pin evidence |
| 2 | UPDI | U5.10 (UPDI) |
