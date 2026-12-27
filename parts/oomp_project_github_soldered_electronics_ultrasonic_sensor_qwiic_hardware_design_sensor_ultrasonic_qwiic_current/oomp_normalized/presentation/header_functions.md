# Ultrasonic Sensor qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · Ultrasonic sensor

TRIG and ECHO reach PA5 and PA4. The header provides 5V and ground. Signal compatibility is unverified.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C2.2, C3.2, U2.4 (VOUT) |
| 2 | ECHO | U1.2 (PA4) |
| 1 | GND | C1.2, C2.1, C3.1, C4.1, K2.4 (GND), K2.5 (SHIELD), K3.3 (GND), K4.4 (GND), K4.5 (SHIELD), K5.2, K5.4, K5.6 and 2 more in the pin evidence |
| 3 | TRIG | U1.3 (PA5) |

## K3 · UPDI programming

Exposes 3V3, GND, UPDI · connects to U1 ATTINY404-SSNR

[Highlight B7](functional_blocks.html#B7) · Physical role `programming/updi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | C1.1, C4.2, K2.3 (3V3), K4.3 (3V3), L1.2, R1.2, R2.2, U1.1 (VDD) |
| 3 | GND | C1.2, C2.1, C3.1, C4.1, K1.1, K2.4 (GND), K2.5 (SHIELD), K4.4 (GND), K4.5 (SHIELD), K5.2, K5.4, K5.6 and 2 more in the pin evidence |
| 2 | UPDI | U1.10 (UPDI) |
