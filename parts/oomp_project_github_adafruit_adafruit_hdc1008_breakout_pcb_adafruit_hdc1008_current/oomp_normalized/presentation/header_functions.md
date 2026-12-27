# Adafruit HDC1008 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · HDC1008 bus and address

SCL and SDY reach SCL and SDA on U1. A0 and A1 set the address and RDY exposes data ready.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | A0 | R5.2, U1.C1 (ADR0) |
| 6 | A1 | R4.2, U1.D1 (ADR1) |
| 2 | GND | C1.2, R4.1, R5.1, U1.B2 (GND) |
| 5 | RDY | R3.1, U1.D2 (DRDYN) |
| 3 | SCL | R1.1, U1.A1 (SCL) |
| 4 | SDY | R2.1, U1.A2 (SDA) |
| 1 | VDD | C1.1, R1.2, R2.2, R3.2, U1.B1 (VDD) |
