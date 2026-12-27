# CH549 type C Power Delivery · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Supply input

Feed the input rail · Exposes GND, VUSB

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, J1.1, J2.1, J3.A1 (GND), J3.A12 (GND1), J3.B1 (GND3), J3.B12 (GND2), J5.1, LED1.K, LED2.K and 2 more in the pin evidence |
| 2 | VUSB | C3.1, J3.A4 (VBUS), J3.A9 (VBUS1), J3.B4 (VBUS3), J3.B9 (VBUS2), J5.2, U1.3 (VI) |

## J5 · Supply input

Feed the input rail · Exposes GND, VUSB

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, J1.1, J2.1, J3.A1 (GND), J3.A12 (GND1), J3.B1 (GND3), J3.B12 (GND2), J4.1, LED1.K, LED2.K and 2 more in the pin evidence |
| 2 | VUSB | C3.1, J3.A4 (VBUS), J3.A9 (VBUS1), J3.B4 (VBUS3), J3.B9 (VBUS2), J4.2, U1.3 (VI) |

## J1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, P1.1, P1.4, P1.5, P1.6, P1.7, RST · connects to U2 CH549G / J3 629722000214

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, J2.1, J3.A1 (GND), J3.A12 (GND1), J3.B1 (GND3), J3.B12 (GND2), J4.1, J5.1, LED1.K, LED2.K and 2 more in the pin evidence |
| 2 | P1.1 | U2.1 (P1.1) |
| 3 | P1.4 | J3.A5 (CC1), U2.2 (P1.4) |
| 4 | P1.5 | J3.B5 (CC2), U2.3 (P1.5) |
| 5 | P1.6 | U2.4 (P1.6) |
| 6 | P1.7 | U2.5 (P1.7) |
| 7 | RST | U2.6 (RST) |

## J2 · Digital I/O

Connect external digital inputs or outputs · Exposes +5V, GND, P2.2, P2.4, P3.0, P3.1, P3.4 · connects to U2 CH549G

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C1.1, R2.1, S1.B2 (2), U1.2 (VO), U2.15 (VCC) |
| 1 | GND | C1.2, C2.2, C3.2, J1.1, J3.A1 (GND), J3.A12 (GND1), J3.B1 (GND3), J3.B12 (GND2), J4.1, J5.1, LED1.K, LED2.K and 2 more in the pin evidence |
| 6 | P2.2 | R3.1, U2.10 (P2.2) |
| 7 | P2.4 | U2.11 (P2.4) |
| 3 | P3.0 | U2.7 (P3.0) |
| 4 | P3.1 | U2.8 (P3.1) |
| 5 | P3.4 | U2.9 (P3.4) |
