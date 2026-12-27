# Adafruit Neo Pot Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** LED1 3535 versus 2020 LED package

## JP1 · LED data + Analog signals

Exposes GND, NEOIN, POT, V+, V-, VCC · connects to R1 RK09K1130D62

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, GNDJMP0.1, JP2.4, LED1.3 (GND), R1.MT1 (MT), R1.MT2 (MT) |
| 5 | NEOIN | LED1.4 (DI) |
| 2 | POT | JP2.2, R1.2 (S) |
| 3 | V+ | JP2.3, R1.3 (E), VCCJMP0.2 |
| 1 | V- | GNDJMP0.2, JP2.1, R1.1 (A) |
| 6 | VCC | C1.1, JP2.6, LED1.1 (VDD), VCCJMP0.1 |

## JP2 · LED data + Analog signals

Exposes GND, NEOOUT, POT, V+, V-, VCC · connects to R1 RK09K1130D62

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, GNDJMP0.1, JP1.4, LED1.3 (GND), R1.MT1 (MT), R1.MT2 (MT) |
| 5 | NEOOUT | LED1.2 (DO) |
| 2 | POT | JP1.2, R1.2 (S) |
| 3 | V+ | JP1.3, R1.3 (E), VCCJMP0.2 |
| 1 | V- | GNDJMP0.2, JP1.1, R1.1 (A) |
| 6 | VCC | C1.1, JP1.6, LED1.1 (VDD), VCCJMP0.1 |
