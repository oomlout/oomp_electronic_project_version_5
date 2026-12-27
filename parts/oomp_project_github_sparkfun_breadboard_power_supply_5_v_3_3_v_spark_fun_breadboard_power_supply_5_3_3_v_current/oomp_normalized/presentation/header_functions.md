# Spark Fun Breadboard Power Supply 5 3.3 V · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Unassigned lands

No connected signal assigned in the available CAD

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP1-Pad1) | — |

## JP2 · Unassigned lands

No connected signal assigned in the available CAD

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP2-Pad1) | — |

## JP3 · Power rails

Exposes VCC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C2.1 (+), C3.1, R1.P$2 (2), R4.P$2 (2), U1.OUT |

## JP4 · Ground access

Connect the common return · Exposes GND

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2 (-), C2.2 (-), C3.2, J1.GND, J1.GNDBREAK, JP5.2, LED2.K (C), R3.P$1 (1), S2.3 (S) |

## JP5 · Supply input contacts

One pin shares the J1 PWR and S1 common net. The other provides GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2 (-), C2.2 (-), C3.2, J1.GND, J1.GNDBREAK, JP4.1, LED2.K (C), R3.P$1 (1), S2.3 (S) |
| 1 | Net-(S1-P) | J1.PWR, S1.2 (P) |
