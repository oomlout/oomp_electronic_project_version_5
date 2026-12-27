# Adafruit Breadboard Neo Pixel · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pixel input

IN reaches LED1 DI through R3. GND and VDD are shared with JP2.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, JP2.2, LED1.VSS (GND) |
| 1 | IN | R3.2 |
| 3 | VDD | JP2.1, LED1.LEDVDD, R1.2 |

## JP2 · Pixel output

OUT on pin 3 reaches LED1 DO via R2. VDD and GND are on pins 1 and 2.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, JP1.2, LED1.VSS (GND) |
| 3 | OUT | R2.2 |
| 1 | VDD | JP1.3, LED1.LEDVDD, R1.2 |
