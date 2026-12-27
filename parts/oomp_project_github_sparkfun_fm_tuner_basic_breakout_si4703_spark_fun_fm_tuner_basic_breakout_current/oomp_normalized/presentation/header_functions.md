# Spark Fun FM Tuner Basic Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Radio antenna contact

The single contact reaches the radio antenna net.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | L1.1 |

## JP1 · Audio signals + Digital I/O

Exposes GND, GPIO1, GPIO2, LOUT, ROUT, SCLK, SDIO and more · connects to U1 SI4703

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, R1.2, U1.12 (GND), U1.15 (DOUT), U1.21 (GND), U1.3 (RFGND), U1.4 (LPI) |
| 2 | GPIO1 | U1.19 (GPIO1) |
| 1 | GPIO2 | U1.18 (GPIO2) |
| 10 | LOUT | C6.2 |
| 9 | ROUT | C7.2 |
| 5 | SCLK | R10.2 |
| 6 | SDIO | R9.2 |
| 7 | VCC | C1.1, C2.1, R2.2, R3.2, R8.2, U1.10 (VIO), U1.11 (VD), U1.16 (VA) |
| 3 | ~{RST} | R12.2 |
| 4 | ~{SEN} | R11.2 |
