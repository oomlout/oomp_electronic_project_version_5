# Spark Fun AVR Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · VCC tap

VCC reaches the USB edge VBUS.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C3.1, C4.A (+), IC1.8 (VCC), JP2.1, JP3.2, R3.2, X1.5V (VBUS) |

## JP5 · Return

GND connects to IC1 and USB ground.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C4.C (-), IC1.4 (GND), JP1.1, JP3.6, LED1.C, LED2.C, LED3.C, LED4.C, X1.GND |

## JP1 · AVR control

D4 and D3 reach PB4 and PB3. RST reaches IC1 and JP3.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D3 | IC1.2 ((CLOCK)PB3), R5.2 |
| 2 | D4 | IC1.3 (PB4) |
| 1 | GND | C3.2, C4.C (-), IC1.4 (GND), JP3.6, JP5.1, LED1.C, LED2.C, LED3.C, LED4.C, X1.GND |
| 4 | RST | IC1.1 (RESET), JP3.5 |

## JP2 · Shared ISP pins

D+, D- and D1 share SCK, MOSI and MISO with JP3. R1 and R2 lead to USB.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+ | IC1.7 ((SCK)PB2), JP3.3, R1.2 |
| 4 | D- | IC1.5 ((MOSI)PB0), JP3.4, R2.2 |
| 3 | D1 | IC1.6 ((MISO)PB1), JP3.1, R4.2 |
| 1 | VCC | C3.1, C4.A (+), IC1.8 (VCC), JP3.2, JP4.1, R3.2, X1.5V (VBUS) |
