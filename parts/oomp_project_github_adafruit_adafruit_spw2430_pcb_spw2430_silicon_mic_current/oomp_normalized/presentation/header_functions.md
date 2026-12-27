# SPW2430 Silicon Mic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Direct and AC mic outputs

Pin 5 reaches U1 OUTPUT directly, pin 4 via 10 uF C1. VIN and VDD span regulator input and output.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C2.2, C3.2, C4.2, U1.2 (GND), U1.3 (GND), U2.2 (GND) |
| 4 | Net-(C1-Pad1) | C1.1 |
| 5 | Net-(U1-OUTPUT) | C1.2, U1.1 (OUTPUT) |
| 2 | VDD | C2.1, C4.1, U1.4 (VDD), U2.5 (OUT) |
| 1 | VIN | C3.1, U2.1 (IN), U2.3 (EN) |
