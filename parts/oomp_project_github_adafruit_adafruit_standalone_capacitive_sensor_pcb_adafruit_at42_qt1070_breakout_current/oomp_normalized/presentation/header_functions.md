# Adafruit AT42 QT1070 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Touch status outputs

Pin 1 carries VDD. Pins 2–6 expose GO and OUT1–4 at IC1 and LED1–5 cathodes.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GO | IC1.3 (G_OUT), LED1.C |
| 3 | OUT1 | IC1.8 (OUT1), LED2.C |
| 4 | OUT2 | IC1.7 (OUT2), LED3.C |
| 5 | OUT3 | IC1.6 (OUT3), LED4.C |
| 6 | OUT4 | IC1.5 (OUT4), LED5.C |
| 1 | VDD | C1.1, IC1.1 (VDD), IC1.2 (MODE), IC1.4 (~{RST}), R6.2, R7.2, R8.2, R9.2, R10.2 |

## JP3 · Touch electrode inputs

Pins 1–5 run through R5–R1 to IC1 IN4, IN3, IN2, IN1 and G_IN. Pin 6 is GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, IC1.14 (VSS) |
| 1 | Net-(JP3-Pad1) | R5.1 |
| 2 | Net-(JP3-Pad2) | R4.1 |
| 3 | Net-(JP3-Pad3) | R3.1 |
| 4 | Net-(JP3-Pad4) | R2.1 |
| 5 | Net-(JP3-Pad5) | R1.1 |
