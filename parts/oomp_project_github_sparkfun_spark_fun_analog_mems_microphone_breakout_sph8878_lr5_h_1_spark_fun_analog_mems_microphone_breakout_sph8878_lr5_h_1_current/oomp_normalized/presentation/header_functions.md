# Spark Fun Analog MEMS Microphone Breakout SPH8878 LR5 H 1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Amplified mic output

AUD on pin 3 comes from OPA344 OUT with R4 and C3 feedback. Pins 1 and 2 carry VCC and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AUD | C3.2, R4.1, U1.1 (OUT) |
| 2 | GND | C2.2, C4.1, R2.1, U1.2 (P$V-), U3.2 (GND), U3.3 (GND), U3.4 (GND) |
| 1 | VCC | C4.2, R1.2, U1.5 (P$V+), U3.5 (VDD) |
