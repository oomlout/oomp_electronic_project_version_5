# sparkfun battery babysitter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP10 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, V_PU · connects to U2 BQ27441-G1 / R14 4.7K

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/i2c/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.GND1 (GND), JP2.2, JP3.2, JP4.2, JP5.1, JP6.1 (-), JP7.2 and 23 more in the pin evidence |
| 4 | SCL | R14.1, U2.2 (SCL) |
| 3 | SDA | R13.1, U2.1 (SDA) |
| 2 | V_PU | R13.2, R14.2, R15.2 |

## JP12 · Control and status

Use the control or status pins · Exposes SYSOFF · connects to U1 BQ24075

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SYSOFF | S1.2 (P), U1.15 (SYSOFF) |

## JP13 · Power rails

Exposes 1.8V

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1.8V | C4.1, U2.5 (VDD) |

## JP11 · Gauge and charger controls

GPOUT reaches U2 and the active-low CE pin reaches U1. No link between them is assumed.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GPOUT | R15.1, U2.12 (GPOUT) |
| 1 | ~{CE} | R8.1, U1.4 (~{CE}) |

## JP2 · Power rails

Exposes GND, V_USB

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.GND1 (GND), JP3.2, JP4.2, JP5.1, JP6.1 (-), JP7.2, JP8.1 and 23 more in the pin evidence |
| 1 | V_USB | C1.1, JP1.VBUS1 (VBUS), JP3.1, JP4.1, U1.13 (IN) |

## JP4 · Power rails

Exposes GND, V_USB

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.GND1 (GND), JP2.2, JP3.2, JP5.1, JP6.1 (-), JP7.2, JP8.1 and 23 more in the pin evidence |
| 1 | V_USB | C1.1, JP1.VBUS1 (VBUS), JP2.1, JP3.1, U1.13 (IN) |

## JP5 · Battery access

Access the battery connections · Exposes BATTERY_IN, GND

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BATTERY_IN | C5.1, JP6.2 (+), R11.2, U2.6 (BAT), U2.8 (SRP) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.GND1 (GND), JP2.2, JP3.2, JP4.2, JP6.1 (-), JP7.2, JP8.1 and 23 more in the pin evidence |

## JP8 · Charger system output

OUT reaches both U1 OUT pins and the JP7 and JP9 connections alongside GND.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.GND1 (GND), JP2.2, JP3.2, JP4.2, JP5.1, JP6.1 (-), JP7.2 and 23 more in the pin evidence |
| 2 | OUT | C3.1, D1.A, D2.A, JP7.1, JP9.2, R16.1, R17.1, U1.10 (OUT), U1.11 (OUT) |
