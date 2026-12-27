# Spark Fun Servo Trigger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Trigger input

BTN and ground allow an external trigger contact.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BTN | U1.12 ((PCINT1/AIN0/ADC1)PA1) |
| 2 | GND | C1.C (-), C5.2, JP2.1, JP3.1, JP4.1, JP9.6, R1.A (CCW), R2.A (CCW), R3.A (CCW), SJ1.1, SJ2.1, U1.14 (GND) and 1 more in the pin evidence |

## JP3 · Power rails

Exposes GND, VCC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C5.2, JP1.2, JP2.1, JP4.1, JP9.6, R1.A (CCW), R2.A (CCW), R3.A (CCW), SJ1.1, SJ2.1, U1.14 (GND) and 1 more in the pin evidence |
| 2 | VCC | C1.A (+), C5.1, JP2.2, JP4.2, JP9.2, R1.C (CW), R2.C (CW), R3.C (CW), R4.2, R5.2, R6.2, U1.1 (VCC) |

## JP4 · Power rails

Exposes GND, VCC

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C5.2, JP1.2, JP2.1, JP3.1, JP9.6, R1.A (CCW), R2.A (CCW), R3.A (CCW), SJ1.1, SJ2.1, U1.14 (GND) and 1 more in the pin evidence |
| 2 | VCC | C1.A (+), C5.1, JP2.2, JP3.2, JP9.2, R1.C (CW), R2.C (CW), R3.C (CW), R4.2, R5.2, R6.2, U1.1 (VCC) |

## JP2 · Servo PWM

MOSI/PWM is shared with programming header JP9. VCC and ground accompany the signal.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C5.2, JP1.2, JP3.1, JP4.1, JP9.6, R1.A (CCW), R2.A (CCW), R3.A (CCW), SJ1.1, SJ2.1, U1.14 (GND) and 1 more in the pin evidence |
| 3 | MOSI/PWM | JP9.4, U1.7 ((PCINT6/OC1A/SDA/MOSI/ADC6)PA6) |
| 2 | VCC | C1.A (+), C5.1, JP3.2, JP4.2, JP9.2, R1.C (CW), R2.C (CW), R3.C (CW), R4.2, R5.2, R6.2, U1.1 (VCC) |
