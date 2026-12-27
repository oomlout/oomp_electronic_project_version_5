# Adafruit Neo Pixel Ring 24 B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pixel data input

Data reaches LED1 DI through R1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP1-Pad1) | R1.1 |

## JP2 · Pixel data output

LED24 DO reaches this contact for cascading.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(LED24-DO) | LED24.2-DOUT (DO) |

## JP3 · Pixel supply

Pixel supply shared by every LED and the bypass bank.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | C2.1, C3.1, C4.1, C5.1, C7.1, C8.1, C10.1, C12.1, C14.1, C16.1, C17.1, C19.1 and 28 more in the pin evidence |

## JP4 · Pixel return

Common GND return for the LED chain.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, C10.2, C12.2, C14.2, C16.2, C17.2, C19.2 and 28 more in the pin evidence |

## JP5 · Pixel supply

Pixel supply shared by every LED and the bypass bank.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | C2.1, C3.1, C4.1, C5.1, C7.1, C8.1, C10.1, C12.1, C14.1, C16.1, C17.1, C19.1 and 28 more in the pin evidence |

## JP6 · Pixel return

Common GND return for the LED chain.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, C10.2, C12.2, C14.2, C16.2, C17.2, C19.2 and 28 more in the pin evidence |
