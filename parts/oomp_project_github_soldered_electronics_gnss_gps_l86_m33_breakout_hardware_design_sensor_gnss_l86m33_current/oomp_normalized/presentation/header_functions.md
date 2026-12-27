# L86-M33 GNSS · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K3 · UART serial

Connect serial transmit and receive lines · Exposes 5V, ANT_DET, FORCE_ON, GND, PPS, RESET, RX5 and more · connects to U2 L86-M33 / U1 NMOS-DUAL

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 5V | JP1.2, JP2.1, R4.1, R7.2 |
| 1 | ANT_DET | U2.8 (AADET_N) |
| 3 | FORCE_ON | R1.1 |
| 7 | GND | C1.1, C2.1, C3.1, C4.1, D3.2 (K), D4.2 (K), K1.2 (GND), K2.2-, Q1.2 (E), R5.2, R6.2, U2.12 (GND) and 2 more in the pin evidence |
| 2 | PPS | JP4.1, U2.6 (1PPS) |
| 4 | RESET | R2.1 |
| 6 | RX5 | R4.2, U1.3 (D1) |
| 5 | TX5 | R7.1, U1.6 (D2) |
