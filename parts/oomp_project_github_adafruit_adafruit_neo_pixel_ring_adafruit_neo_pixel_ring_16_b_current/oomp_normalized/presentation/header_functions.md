# Adafruit Neo Pixel Ring 16 B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Ring ground

Both contacts share the ring GND and bypass returns.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C4.2, C5.2, C6.2, C8.2, JP6.1, LED1.3-GND (GND), LED2.3-GND (GND), LED3.3-GND (GND), LED4.3-GND (GND), LED5.3-GND (GND), LED6.3-GND (GND) and 10 more in the pin evidence |

## JP6 · Ring ground

Both contacts share the ring GND and bypass returns.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C4.2, C5.2, C6.2, C8.2, JP4.1, LED1.3-GND (GND), LED2.3-GND (GND), LED3.3-GND (GND), LED4.3-GND (GND), LED5.3-GND (GND), LED6.3-GND (GND) and 10 more in the pin evidence |

## JP1 · Ring input

IN feeds LED1 DI through R1, value unspecified.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN | R1.1 |

## JP2 · Ring output

OUT comes directly from LED16 DO.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT | LED16.2-DOUT (DO) |

## JP3 · Ring supply

Both contacts share +5V with all 16 pixel VDD pins.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C2.1, C4.1, C5.1, C6.1, C8.1, JP5.1, LED1.1-VDD (VDD), LED2.1-VDD (VDD), LED3.1-VDD (VDD), LED4.1-VDD (VDD), LED5.1-VDD (VDD), LED6.1-VDD (VDD) and 10 more in the pin evidence |

## JP5 · Ring supply

Both contacts share +5V with all 16 pixel VDD pins.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C2.1, C4.1, C5.1, C6.1, C8.1, JP3.1, LED1.1-VDD (VDD), LED2.1-VDD (VDD), LED3.1-VDD (VDD), LED4.1-VDD (VDD), LED5.1-VDD (VDD), LED6.1-VDD (VDD) and 10 more in the pin evidence |
