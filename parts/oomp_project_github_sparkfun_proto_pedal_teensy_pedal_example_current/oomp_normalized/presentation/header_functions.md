# teensy pedal example · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. The Teensy placeholder is also outside. Verify intended placement before reuse. · All five potentiometers lie beyond the original Eagle dimension rectangle.

## J1 · Audio input

Feeds the audio path through coupling capacitor C2.

[Highlight B1](functional_blocks.html#B1) · Physical role `audio/amplifier`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(C2--) | C2.2 (-) |

## J2 · Audio output

Takes the output through coupling capacitor C5.

[Highlight B1](functional_blocks.html#B1) · Physical role `audio/amplifier`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(C5--) | C5.2 (-) |
