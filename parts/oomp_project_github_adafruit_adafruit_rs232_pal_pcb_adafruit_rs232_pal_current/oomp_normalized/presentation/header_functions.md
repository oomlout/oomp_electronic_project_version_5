# Adafruit RS232 Pal · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial logic contacts

R1OUT, R2OUT, T1IN and T2IN expose the logic side of IC2 alongside VCC and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C2.1, C3.1, C17.2, IC2.15 (GND) |
| 2 | R1OUT | IC2.12 (R1OUT) |
| 4 | R2OUT | IC2.9 (R2OUT) |
| 1 | T1IN | IC2.11 (T1IN) |
| 3 | T2IN | IC2.10 (T2IN) |
| 6 | VCC | C17.1, IC2.16 (VCC) |

## JP2 · RS-232 line contacts

R1IN, R2IN, T1OUT and T2OUT expose the MAX3232 line side alongside V+ and V-.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | R1IN | IC2.13 (R1IN) |
| 3 | R2IN | IC2.8 (R2IN) |
| 6 | T1OUT | IC2.14 (T1OUT) |
| 4 | T2OUT | IC2.7 (T2OUT) |
| 1 | V+ | C2.2, IC2.2 (V+) |
| 2 | V- | C3.2, IC2.6 (V-) |
