# Spark Fun Si4703 Eval · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes 3.3V, GND, GPIO1, GPIO2, SCLK, SDIO, ~{RST} and more · connects to U1 SI4703

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C1.1, C2.1, C6.2, R2.2, R3.2, R8.2, U1.10 (VIO), U1.11 (VD), U1.16 (VA), U3.8 (VDD) |
| 8 | GND | C1.2, C2.2, C3.1, C4.1, C6.1, C9.2, L1.2, R1.2, U1.12 (GND), U1.15 (DOUT), U1.21 (GND), U1.3 (RFGND) and 3 more in the pin evidence |
| 2 | GPIO1 | U1.19 (GPIO1) |
| 1 | GPIO2 | U1.18 (GPIO2) |
| 5 | SCLK | R10.2 |
| 6 | SDIO | R9.2 |
| 3 | ~{RST} | R12.2 |
| 4 | ~{SEN} | R11.2 |
