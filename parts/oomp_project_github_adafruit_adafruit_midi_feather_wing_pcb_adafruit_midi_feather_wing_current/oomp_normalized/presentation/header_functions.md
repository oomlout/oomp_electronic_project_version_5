# Adafruit MIDI Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · MIDI serial

RX comes from OK2. TX feeds OUT_SINK through R4. SCL and SDA have no peer.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | OK2.6 (VCC), R1.2, R3.1, R5.1, R6.1 |
| 27 | EN | — |
| 4 | GND | MIDIOUT0.2, MIDIOUT0.PE (MT), MIDIOUT0.PE@ (MT), OK2.5 (GND), X2.1 |
| 19 | H | — |
| 20 | I | — |
| 21 | J | — |
| 22 | K | — |
| 23 | L | — |
| 24 | M | — |
| 14 | MIDI_RX | D2.C, OK2.4 (OUT), R3.2 |
| 15 | MIDI_TX | D3.C, R4.2 |
| 25 | N | — |
| 18 | SCL | — |
| 17 | SDA | — |
| 26 | USB | — |
| 28 | VBAT | — |
| 3 | AREF | — |
| 5 | A | — |
| 6 | B | — |
| 7 | C | — |
| 8 | D | — |
| 9 | E | — |
| 10 | F | — |
| 13 | MISO | — |
| 12 | MOSI | — |
| 11 | SCK | — |
| 16 | G | — |
| 1 | RESET | — |
