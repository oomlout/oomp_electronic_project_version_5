# Adafruit MAX4466 Mic Amp · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Microphone output

Pin 3 reaches MAX4466 OUT and VR1. VCC and GND reach the analog rails through FB2 and FB1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | FB1.1 (P$1) |
| 3 | Net-(C3-P$1) | C3.1 (P$1), U1.4 (OUT), VR1.1 (A), VR1.2 (S) |
| 1 | VCC | FB2.2 (P$2) |
