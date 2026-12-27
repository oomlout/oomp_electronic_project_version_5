# Adafruit Neo Jewel 7 SK6812 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## GND'0 · Pixel return

Both ground pads share the seven LED returns and the capacitor returns.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C6.2, C10.2, GND0.1, LED1.3-GND (GND), LED2.3-GND (GND), LED3.3-GND (GND), LED4.3-GND (GND), LED5.3-GND (GND), LED6.3-GND (GND), LED7.3-GND (GND) |

## GND0 · Pixel return

Both ground pads share the seven LED returns and the capacitor returns.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C6.2, C10.2, GND'0.1, LED1.3-GND (GND), LED2.3-GND (GND), LED3.3-GND (GND), LED4.3-GND (GND), LED5.3-GND (GND), LED6.3-GND (GND), LED7.3-GND (GND) |

## INPUT0 · Pixel data input

The single input pad feeds LED1 DI through 470 ohm R1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(INPUT0-Pad1) | R1.1 |

## OUTPUT0 · Pixel data output

The single output pad connects directly to LED7 DO at the end of the chain.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(LED7-DO) | LED7.2-DOUT (DO) |

## PWR0 · Pixel supply

VDD supplies all seven LEDs and the four bypass capacitors.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | C1.1, C2.1, C6.1, C10.1, LED1.1-VDD (VDD), LED2.1-VDD (VDD), LED3.1-VDD (VDD), LED4.1-VDD (VDD), LED5.1-VDD (VDD), LED6.1-VDD (VDD), LED7.1-VDD (VDD) |
