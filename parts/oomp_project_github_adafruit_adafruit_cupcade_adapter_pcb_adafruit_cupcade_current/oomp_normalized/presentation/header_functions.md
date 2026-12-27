# Adafruit Cupcade · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## SPEAKER0 · Audio signals

Exposes GND

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | AUDIO0.1, BUTTON_A0.2, BUTTON_B0.2, BUTTON_CREDIT0.2, BUTTON_START0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JOYSTICK0.1, JP1.14 (GND), JP1.20 (GND) and 5 more in the pin evidence |
| 1 | N$3 | C1.- |

## BUTTON_A0 · Button input

Exposes A, GND

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A | JP1.13 (GPIO21) |
| 2 | GND | AUDIO0.1, BUTTON_B0.2, BUTTON_CREDIT0.2, BUTTON_START0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JOYSTICK0.1, JP1.14 (GND), JP1.20 (GND), JP1.25 (GND) and 5 more in the pin evidence |

## BUTTON_B0 · Button input

Exposes B, GND

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B | JP1.15 (GPIO22_27) |
| 2 | GND | AUDIO0.1, BUTTON_A0.2, BUTTON_CREDIT0.2, BUTTON_START0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JOYSTICK0.1, JP1.14 (GND), JP1.20 (GND), JP1.25 (GND) and 5 more in the pin evidence |

## BUTTON_CREDIT0 · Button input

Exposes CREDIT, GND

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CREDIT | JP1.16 (GPIO23) |
| 2 | GND | AUDIO0.1, BUTTON_A0.2, BUTTON_B0.2, BUTTON_START0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JOYSTICK0.1, JP1.14 (GND), JP1.20 (GND), JP1.25 (GND) and 5 more in the pin evidence |

## BUTTON_START0 · Button input

Exposes GND, START

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | AUDIO0.1, BUTTON_A0.2, BUTTON_B0.2, BUTTON_CREDIT0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JOYSTICK0.1, JP1.14 (GND), JP1.20 (GND), JP1.25 (GND) and 5 more in the pin evidence |
| 1 | START | JP1.12 (GPIO18) |

## AUDIO0 · Audio signals

Exposes 1/2, GND

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 1/2 | IC2.3 (+IN), IC2.5 (+IN), R4.1, R5.2 |
| 3 | 1/2 | IC2.3 (+IN), IC2.5 (+IN), R4.1, R5.2 |
| 1 | GND | BUTTON_A0.2, BUTTON_B0.2, BUTTON_CREDIT0.2, BUTTON_START0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JOYSTICK0.1, JP1.14 (GND), JP1.20 (GND), JP1.25 (GND) and 5 more in the pin evidence |

## JOYSTICK0 · Analog signals

Measure or supply an analog signal · Exposes +5V, GND, XOUT, YOUT

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C2.1, C3.1, IC1.3 (V+), IC2.8 (V+), JP1.2 (5.0V), JP1.4 (5.0V), R1.1, R4.2 |
| 1 | GND | AUDIO0.1, BUTTON_A0.2, BUTTON_B0.2, BUTTON_CREDIT0.2, BUTTON_START0.2, C2.2, C3.2, IC1.12 (GND), IC2.4 (V-), JP1.14 (GND), JP1.20 (GND), JP1.25 (GND) and 5 more in the pin evidence |
| 4 | XOUT | IC1.5 (+IN), IC1.6 (-IN) |
| 3 | YOUT | IC1.10 (-IN), IC1.9 (+IN) |
| 2 | unconnected-(JOYSTICK0-Pad2) | — |
