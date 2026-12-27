# Spark Fun IR Receiver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · IR receiver output

Read OUT from the receiver beside VCC and ground.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, U1.1 (GND), U1.4 (GND2), U1.5 (GND1) |
| 2 | OUT | C2.1, R2.1, U1.3 (OUT) |
| 3 | VCC | R1.1, R2.2 |
