# Simple Light Sensor qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · Sensor input and ground

Access the A0 signal shared with K1 and the ATtiny404, with its R1 and C1 network.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/sensor`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A0 | C1.2, K1.1, R1.1, U1.3 (PA5) |
| 1 | GND | C1.1, C2.2, D1.2 (K), K1.2, K3.4 (GND), K3.5 (SHIELD), K4.3 (GND), K5.4 (GND), K5.5 (SHIELD), K6.2, K6.4, K6.6 and 1 more in the pin evidence |

## K4 · UPDI programming

Exposes 3V3, GND, UPDI · connects to U1 ATTINY404-SSNR

[Highlight B7](functional_blocks.html#B7) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | C2.1, K3.3 (3V3), K5.3 (3V3), R1.2, R3.2, R4.2, U1.1 (VDD) |
| 3 | GND | C1.1, C2.2, D1.2 (K), K1.2, K2.1, K3.4 (GND), K3.5 (SHIELD), K5.4 (GND), K5.5 (SHIELD), K6.2, K6.4, K6.6 and 1 more in the pin evidence |
| 2 | UPDI | U1.10 (UPDI) |
