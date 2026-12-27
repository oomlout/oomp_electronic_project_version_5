# Adafruit Mini Analog Thumbstick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Analog signals

Measure or supply an analog signal · Exposes 3.3V, GND, XOUT, YOUT · connects to JOY1 JOYSTICK_ANALOG_XY

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JOY1.X+ (E), JOY1.Y+ (E), JP2.1 |
| 4 | GND | JOY1.X- (A), JOY1.Y- (A), JP2.4 |
| 3 | XOUT | JOY1.X (S), JP2.3 |
| 2 | YOUT | JOY1.Y (S), JP2.2 |

## JP2 · Analog signals

Measure or supply an analog signal · Exposes 3.3V, GND, XOUT, YOUT · connects to JOY1 JOYSTICK_ANALOG_XY

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JOY1.X+ (E), JOY1.Y+ (E), JP1.1 |
| 4 | GND | JOY1.X- (A), JOY1.Y- (A), JP1.4 |
| 3 | XOUT | JOY1.X (S), JP1.3 |
| 2 | YOUT | JOY1.Y (S), JP1.2 |
