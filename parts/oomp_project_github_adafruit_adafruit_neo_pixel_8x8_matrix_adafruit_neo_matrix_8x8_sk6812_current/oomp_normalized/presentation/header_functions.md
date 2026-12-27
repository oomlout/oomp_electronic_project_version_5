# Adafruit Neo Matrix 8x8 SK6812 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm SK6812 versus WS2812B for all 64 pixels.

## JP1 · Pixel input

Data feeds LED1 DI through R1. VDD and GND feed the matrix.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 123 more in the pin evidence |
| 1 | N$10 | R1.1 |
| 2 | VDD | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C9.1, C10.1, C11.1, C12.1, C13.1 and 109 more in the pin evidence |

## JP2 · Pixel extension

LED64 DO passes out alongside VDD and GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 123 more in the pin evidence |
| 1 | N$9 | LED64.2-DOUT (DO) |
| 2 | VDD | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C9.1, C10.1, C11.1, C12.1, C13.1 and 109 more in the pin evidence |
