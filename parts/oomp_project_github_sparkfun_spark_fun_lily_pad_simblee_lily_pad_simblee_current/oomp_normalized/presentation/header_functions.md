# Lily Pad Simblee · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 5V, DTR, GND, RXI, TXO · connects to R5 1K / U3 RFD77101

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C9.1, D1.C, D4.A, S2.1, U1.1 (VIN), U2.4 (VIN) |
| 1 | DTR | R5.1 |
| 5 | GND | C1.2, C2.2, C9.2, C10.2, D2.C, JP1.1 (2), R2.2, S2.3, S3.1, U$41.1, U1.2 (GND), U2.2 (VSS) and 7 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C9.2, C10.2, D2.C, JP1.1 (2), R2.2, S2.3, S3.1, U$41.1, U1.2 (GND), U2.2 (VSS) and 7 more in the pin evidence |
| 3 | RXI | R4.1 |
| 2 | TXO | U3.23 (P0.01/AIN2) |
