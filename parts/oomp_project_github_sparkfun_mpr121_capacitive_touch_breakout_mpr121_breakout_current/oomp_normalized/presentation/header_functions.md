# MPR121 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Power rails

Exposes 3.3V

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, IC1.20 (VDD), R2.2, R3.2, R4.2 |

## JP1 · Touch controller address

ADDR exposes the controller address selection pin.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADDR | IC1.4 (ADDR), SJ1.2 |

## JP3 · Capacitive electrodes

ELE0 through ELE11 provide the twelve sensing connections on the MPR121.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | ELE0 | IC1.8 (ELE0) |
| 11 | ELE1 | IC1.9 (ELE1) |
| 10 | ELE2 | IC1.10 (ELE2) |
| 9 | ELE3 | IC1.11 (ELE3) |
| 8 | ELE4 | IC1.12 (ELE4/LED0) |
| 7 | ELE5 | IC1.13 (ELE5/LED1) |
| 6 | ELE6 | IC1.14 (ELE6/LED2) |
| 5 | ELE7 | IC1.15 (ELE7/LED3) |
| 4 | ELE8 | IC1.16 (ELE8/LED4) |
| 3 | ELE9 | IC1.17 (ELE9/LED5) |
| 2 | ELE10 | IC1.18 (ELE10/LED6) |
| 1 | ELE11 | IC1.19 (ELE11/LED7) |

## JP5 · Ground access

Connect the common return · Exposes GND

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, IC1.6 (VSS), R1.1, SJ1.1 |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes SCL, SDA, ~{IRQ} · connects to IC1 MPR121

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | IC1.2 (SCL), SJ3.1 |
| 3 | SDA | IC1.3 (SDA), SJ2.1 |
| 1 | ~{IRQ} | IC1.1 (~{IRQ}), SJ4.1 |
