# Adafruit Ultimate GPS · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes 1PPS, 3.3V, ENABLE, FIX, GND, RX, TX and more · connects to U1 FGPMMOPA6H / U2 MIC5225-3.3

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1PPS | U1.P$13 (1PPS) |
| 9 | 3.3V | C1.1, C2.1, FB1.2 (P$2), R3.1, U1.P$1 (VCC) |
| 8 | ENABLE | R2.1, U2.3 (EN) |
| 6 | FIX | LED1.A, U1.P$5 (3D-FIX) |
| 3 | GND | B1.-, C1.2, C2.2, C3.2, R1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.P$12 (GND), U1.P$19 (GND), U1.P$3 (GND), U1.P$8 (GND), U2.2 (GND) |
| 4 | RX | D1.C |
| 5 | TX | U1.P$9 (TX) |
| 7 | VBACKUP | D2.C, U1.P$4 (VBACKUP) |
| 2 | VIN | C3.1, R2.2, U2.1 (IN) |
