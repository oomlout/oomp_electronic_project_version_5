# Spark Fun Analog MEMS Microphone Breakout VM2020 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Differential mic output

Pins 3 and 4 carry OUT+ and OUT- directly from U1.7 and U1.1. Pins 1 and 2 carry GND and VCC.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C4.1, U1.2 (GND), U1.3 (GND), U1.4 (GND), U1.5 (GND), U1.8 (GND) |
| 3 | OUT+ | U1.7 (OUT+) |
| 4 | OUT- | U1.1 (OUT-) |
| 2 | VCC | C4.2, U1.6 (VDD) |
