# Adafruit Eye Lights LED Glasses Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SWD debug

RESET, SWCLK and SWDIO only. Check return and target supply separately.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | RESET | MDBT1.40 (P0.18/RESET), SW3.B (S), SW3.B' (S1) |
| 1 | SWCLK | MDBT1.53 (SWDCLK) |
| 2 | SWDIO | MDBT1.51 (SWDIO) |
