# Adafruit AR1100 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · Touch contacts

X+, X−, Y+ and Y− share IC1 and the flex socket.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | X+ | IC1.7 (X+), U$7.3 (2) |
| 4 | X- | IC1.14 (X-), R2.2, U$7.1 (4) |
| 2 | Y+ | IC1.15 (Y+), U$7.2 (3) |
| 3 | Y- | IC1.16 (Y-), U$7.4 (1) |

## CN2 · Serial access

RX and TX reach IC1. +5V feeds D3.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | D3.A |
| 2 | GND | C1.2, C2.2, C3.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+), R1.1, X1.GND, X1.GND1 (GND), X1.GND2 (GND) and 3 more in the pin evidence |
| 4 | RX | IC1.12 (RX) |
| 3 | TX | IC1.10 (TX) |
