# NCP1402 3.3 V Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 3.3 V title, NCP1402 output suffix unspecified

## JP1 · Power rails

Exposes GND, VIN, VOUT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), U1.4 (GND) |
| 3 | VIN | C1.A (+), L1.P$1 (1) |
| 2 | VOUT | C2.A (+), D1.C, U1.1 (EN), U1.2 (OUT) |
