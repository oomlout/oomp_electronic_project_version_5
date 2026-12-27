# Adafruit HUSB238 USB C PD Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes SCL, SDA, VOUT · connects to X3 HUSB238

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | X3.7 (SCL) |
| 3 | SDA | X3.6 (SDA) |
| 1 | VOUT | C2.1, C3.1, C4.1, Q1.5678 (D), X4.1 |

## JP4 · USB data

Access the USB data pair · Exposes D+, D-, GND · connects to X1 USB Type C / X3 HUSB238

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D+ | X1.A6 (D+), X1.B6 (D+), X3.2 (D+) |
| 2 | D- | X1.A7 (D-), X1.B7 (D-), X3.3 (D-) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, SJ1.2, SJ2.2, SJ3.2, SJ4.2, SJ5.2, SJ6.1, SJ7.1, X1.A1B12 (GND) and 3 more in the pin evidence |
