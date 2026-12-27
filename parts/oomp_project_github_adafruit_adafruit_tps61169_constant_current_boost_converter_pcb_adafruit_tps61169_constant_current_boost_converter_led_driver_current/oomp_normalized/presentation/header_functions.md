# Adafruit TPS61169 Constant Current Boost Converter LED Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · LED boost and PWM

VIN supplies U3. PWM reaches SHDN. Pins 4 and 5 share +24V and LEDK with X1. LEDK also reaches FB.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +24V | C2.1, C8.1, D2.C, X1.2 |
| 2 | GND | C1.2, C2.2, C7.2, C8.2, R2.1, R3.1, R4.1, R5.1, R7.1, U3.2 (GND), X2.2 |
| 5 | LEDK | C1.1, R7.2, SW2.1OFF, SW2.2OFF, SW2.3OFF, SW2.4OFF, U3.3 (FB), X1.1 |
| 3 | PWM | R1.1, U3.4 (SHDN) |
| 1 | VIN | C7.1, L1.P$1 (1), R1.2, U3.5 (VIN), X2.1 |
