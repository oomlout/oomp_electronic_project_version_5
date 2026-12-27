# Adafruit Neo Pixel Ring 24 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pixel data input

Data reaches LED1 DI directly.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP1-Pad1) | LED1.DI |

## JP2 · Pixel data output

LED24 DO reaches this contact for cascading.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | LED24.DO |

## JP3 · Pixel supply

Pixel supply shared by every LED and the bypass bank.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | C2.1, C3.1, C4.1, C5.1, C7.1, C8.1, C9.1, C10.1, C12.1, C14.1, C15.1, C16.1 and 54 more in the pin evidence |

## JP4 · Pixel return

Common GND return for the LED chain.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, C9.2, C10.2, C12.2, C14.2, C15.2, C16.2 and 30 more in the pin evidence |
