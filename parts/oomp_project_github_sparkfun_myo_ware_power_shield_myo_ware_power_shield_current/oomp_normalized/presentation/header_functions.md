# Myo Ware Power Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Cell supply

VCC and GND share both holders. SIG has no peer.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BAT1.2 (-), BAT2.2 (-), JP1.3 (1) |
| 3 | SIG | — |
| 1 | VCC | BAT1.1 (+), BAT2.1 (+) |

## JP1 · Raw row

GND shares both cell negatives. RAW and SHLD have no peer.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BAT1.2 (-), BAT2.2 (-), JP2.2 |
| 1 | RAW | — |
| 2 | SHLD | — |
