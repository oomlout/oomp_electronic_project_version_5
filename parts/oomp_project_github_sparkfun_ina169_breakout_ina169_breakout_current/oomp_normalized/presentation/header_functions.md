# INA169 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Positive sense contact

VIN+ reaches the positive sense pin on U1. JP2 provides the other sense contact.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN+ | R1.1, R3.P$1 (1), U1.3 (VIN+) |

## JP2 · Negative sense contact

VIN- reaches the negative sense pin on U1. JP1 provides the other sense contact.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN- | R1.2, R3.P$2 (2), U1.4 (VIN-) |

## JP5 · Power rails

Exposes VCC

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.2, U1.5 (V+) |

## JP6 · Ground access

Connect the common return · Exposes GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, R2.1, R4.P$1 (1), U1.2 (GND) |

## JP7 · Current monitor output

VOUT connects to U1 OUT on the INA169 for reading the shunt measurement.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VOUT | R2.2, R4.P$2 (2), U1.1 (OUT) |
