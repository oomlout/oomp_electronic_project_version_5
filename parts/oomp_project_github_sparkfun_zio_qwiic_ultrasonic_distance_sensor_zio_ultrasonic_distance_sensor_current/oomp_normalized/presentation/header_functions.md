# Zio Ultrasonic Distance Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Ultrasonic trigger and echo

TRIG reaches STM8 PB3 with R21 to ground. ECHO reaches PB2. Pins 1 and 4 carry +3V3 and GND.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C2.2, C5.1, C9.1, C10.2, J2.2 (VCC), J3.2 (VCC), J5.4 (P$4), JP2.2, R8.2, R12.2, R19.2, U1.4 (V+) and 2 more in the pin evidence |
| 3 | ECHO | U2.12 (PB2) |
| 4 | GND | C2.1, C3.2, C4.1, C5.2, C10.1, C15.1, C16.1, C17.1, J2.1 (GND), J2.5, J2.6, J3.1 (GND) and 12 more in the pin evidence |
| 2 | TRIG | R21.1, U2.13 (PB3) |

## J5 · STM8 programming and reset

SWIM reaches U2 PA0 and NRST shares R19 and C4. Pins 1 and 4 carry GND and +3V3.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3V3 | C2.2, C5.1, C9.1, C10.2, J1.1 (P$1), J2.2 (VCC), J3.2 (VCC), JP2.2, R8.2, R12.2, R19.2, U1.4 (V+) and 2 more in the pin evidence |
| 1 | GND | C2.1, C3.2, C4.1, C5.2, C10.1, C15.1, C16.1, C17.1, J1.4 (P$4), J2.1 (GND), J2.5, J2.6 and 12 more in the pin evidence |
| 2 | NRST | C4.2, R19.1, U2.4 (NRST) |
| 3 | SWIM | U2.3 (PA0) |
