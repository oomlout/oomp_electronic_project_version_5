# Spark Fun MAX3232 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · RS-232 translator pins

R1IN, R2IN, T1OUT and T2OUT expose the MAX3232 line side alongside the complementary logic contacts.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C3.2, C4.2, C5.2, U1.15 (GND) |
| 3 | R1IN | U1.13 (R1IN) |
| 9 | R1OUT | U1.12 (R1OUT) |
| 4 | R2IN | U1.8 (R2IN) |
| 10 | R2OUT | U1.9 (R2OUT) |
| 7 | T1IN | U1.11 (T1IN) |
| 1 | T1OUT | U1.14 (T1OUT) |
| 8 | T2IN | U1.10 (T2IN) |
| 2 | T2OUT | U1.7 (T2OUT) |
| 5 | VCC | C5.1, U1.16 (VCC) |
