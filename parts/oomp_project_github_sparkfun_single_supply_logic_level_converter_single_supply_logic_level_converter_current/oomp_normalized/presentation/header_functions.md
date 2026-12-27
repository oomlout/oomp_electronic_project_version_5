# Single Supply Logic Level Converter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Power rails

Exposes 5V, GND, VCCA

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C2.1, C3.1, R5.2, U1.14 (VCCB), U2.2 (VOUT), U3.1 (IN), U3.3 (EN) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.-, D1.C, J3.1, J4.1, JP7.1, R2.1 and 10 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.-, D1.C, J3.1, J4.1, JP7.1, R2.1 and 10 more in the pin evidence |
| 3 | VCCA | C1.1, C7.+, R1.P$2 (2), R3.2, R4.2, U1.1 (VCCA), U1.8 (OE), U3.5 (OUT) |

## J3 · Ground access

Connect the common return · Exposes GND

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.-, D1.C, J4.1, JP3.2, JP3.4, JP7.1 and 11 more in the pin evidence |

## J4 · Ground access

Connect the common return · Exposes GND

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.-, D1.C, J3.1, JP3.2, JP3.4, JP7.1 and 11 more in the pin evidence |

## J1 · Logic translator A side

A1 through A4 expose the translator channels opposite B1 through B4.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | A1 | U1.2 (A1) |
| 3 | A2 | U1.3 (A2) |
| 2 | A3 | U1.4 (A3) |
| 1 | A4 | U1.5 (A4) |

## J2 · Logic translator B side

B1 through B4 expose the translator channels opposite A1 through A4.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | B1 | U1.13 (B1) |
| 3 | B2 | U1.12 (B2) |
| 2 | B3 | U1.11 (B3) |
| 1 | B4 | U1.10 (B4) |

## JP7 · Supply input

Feed the input rail · Exposes GND, VIN

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.-, D1.C, J3.1, J4.1, JP3.2, JP3.4 and 11 more in the pin evidence |
| 2 | VIN | C6.1, L1.P$2 (2), U2.5 (VIN), U2.6 (EN), U2.7 (UVLO), U2.8 (PS) |
