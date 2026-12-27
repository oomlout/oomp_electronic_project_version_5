# Adafruit PB86 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Switch contacts

Exposes COM, LEDA, LEDC, NC, NO · connects to SW1 PB86_STEPSWITCH

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | COM | JP2.1, SW1.1A (P), SW1.1B (P) |
| 4 | LEDA | JP2.4, SW1.LED+ (A) |
| 5 | LEDC | JP2.5, SW1.LED- (C) |
| 3 | NC | JP2.3, SW1.3 (O) |
| 2 | NO | JP2.2, SW1.2 (S) |

## JP2 · Switch contacts

Exposes COM, LEDA, LEDC, NC, NO · connects to SW1 PB86_STEPSWITCH

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | COM | JP1.1, SW1.1A (P), SW1.1B (P) |
| 4 | LEDA | JP1.4, SW1.LED+ (A) |
| 5 | LEDC | JP1.5, SW1.LED- (C) |
| 3 | NC | JP1.3, SW1.3 (O) |
| 2 | NO | JP1.2, SW1.2 (S) |
