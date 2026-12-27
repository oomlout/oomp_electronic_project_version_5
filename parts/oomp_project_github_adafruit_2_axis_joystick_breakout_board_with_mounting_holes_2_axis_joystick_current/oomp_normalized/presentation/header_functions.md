# 2-Axis Joystick Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Joystick axes and select

H and V expose the two stick axes and SEL+ reaches the integrated switch.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | Net-(U1-H) | U1.H2 (H) |
| 5 | Net-(U1-H+) | U1.H1 (H+), U1.V1 (V+) |
| 1 | Net-(U1-H-) | U1.B2A (SEL-), U1.H3 (H-), U1.V3 (V-) |
| 2 | Net-(U1-SEL+) | U1.B1A (SEL+) |
| 4 | Net-(U1-V) | U1.V2 (V) |
