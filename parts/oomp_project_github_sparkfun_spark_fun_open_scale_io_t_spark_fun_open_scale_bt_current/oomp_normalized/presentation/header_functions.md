# SparkFun OpenScale - IoT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Power enable

PWR_EN to U4.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWR_EN | R14.1, U4.3 (EN) |

## J11 · B channel

/B+ to U3. /B- to U3.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /B+ | J13.1 (Pin_1), U3.10 (INB+) |
| 2 | /B- | J13.2 (Pin_2), U3.9 (INB-) |

## J1 · Bridge corner

GND to U2. Net-(J1-Pin_1) to J3. Net-(J1-Pin_2) to J2.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, C17.2 and 56 more in the pin evidence |
| 1 | Net-(J1-Pin_1) | J3.1 (Pin_1) |
| 2 | Net-(J1-Pin_2) | J2.2 (Pin_2) |

## J2 · Bridge corner

A- to J12. Net-(J1-Pin_2) to J1. Net-(J2-Pin_1) to J4.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A- | J12.3 (Pin_3), J15.1 (Pin_1), R8.1 |
| 2 | Net-(J1-Pin_2) | J1.2 (Pin_2) |
| 1 | Net-(J2-Pin_1) | J4.1 (Pin_1) |

## J3 · Bridge corner

A+ to J12. Net-(J1-Pin_1) to J1. Net-(J3-Pin_2) to J4.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A+ | J12.2 (Pin_2), J15.2 (Pin_2), R5.1 |
| 1 | Net-(J1-Pin_1) | J1.1 (Pin_1) |
| 2 | Net-(J3-Pin_2) | J4.2 (Pin_2) |

## J4 · Bridge corner

Net-(J2-Pin_1) to J2. Net-(J3-Pin_2) to J3. VDDA to C3.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J2-Pin_1) | J2.1 (Pin_1) |
| 2 | Net-(J3-Pin_2) | J3.2 (Pin_2) |
| 3 | VDDA | C3.1, C4.1, J12.5 (Pin_5), J14.1 (Pin_1), L2.1 |

## J8 · Temperature

TEMP_DATA also reaches J7. Verify the sensor protocol and 3.3V supply.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C7.1, C8.1, C9.1, C10.1, C19.1, J7.1 (Pin_1), J9.2 (Pin_2), JP2.2 (B), JP3.2 (B), JP4.2 (B), JP6.2 (B), JP7.1 (A) and 14 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, C17.2 and 56 more in the pin evidence |
| 2 | TEMP_DATA | J7.2 (Pin_2), R1.1, U6.18 (IOA14) |

## J12 · A channel

A+ to J15. A- to J15. GND to U2. VDDA to C3.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A+ | J3.3 (Pin_3), J15.2 (Pin_2), R5.1 |
| 3 | A- | J2.3 (Pin_3), J15.1 (Pin_1), R8.1 |
| 1 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, C17.2 and 55 more in the pin evidence |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, C17.2 and 55 more in the pin evidence |
| 5 | VDDA | C3.1, C4.1, J4.3 (Pin_3), J14.1 (Pin_1), L2.1 |

## J10 · Serial interface

5V to U3. GND to U2. Interface_RX1 to Q6. Interface_TX1 to Q5.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C5.1, C6.1, C17.1, C18.1, F2.2, JP7.3 (C), Q2.2 (E), R14.2, R23.2, R24.2, U3.1 (VSUP), U4.1 (VIN) and 1 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, C17.2 and 55 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C14.2, C15.2, C17.2 and 55 more in the pin evidence |
| 3 | Interface_RX1 | Q6.3 (D), R23.1 |
| 2 | Interface_TX1 | Q5.3 (D), R24.1 |
| 1 | unconnected-(J10-Pin_1-Pad1) | — |
