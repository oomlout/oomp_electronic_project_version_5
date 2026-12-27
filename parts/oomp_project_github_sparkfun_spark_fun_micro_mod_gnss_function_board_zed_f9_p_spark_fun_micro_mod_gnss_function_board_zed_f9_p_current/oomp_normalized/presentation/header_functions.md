# Spark Fun Micro Mod GNSS Function Board ZED F9 P · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J10 · RTCM serial

GND to U1. RX2/RTCM to U7. TX2/RTCM to U7.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |
| 1 | RX2/RTCM | U7.7 (A5) |
| 2 | TX2/RTCM | U7.14 (Y4) |

## J6 · Backup rail

V_BATT to U8.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | V_BATT | BT1.+, C11.1, R5.1, U8.36 (V_BCKUP) |

## J11 · Safe boot

ZED_~{SAFEBOOT} to U8.

[Highlight B55](functional_blocks.html#B55) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ZED_~{SAFEBOOT} | U8.50 (~{SAFEBOOT}) |

## J3 · ZED supply

V_ZED to U1.

[Highlight B56](functional_blocks.html#B56) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | V_ZED | C3.1, C4.1, C6.1, C7.1, C12.1, C13.1, C15.1, C16.1, D4.A, D5.A, I2CPUR0.2, R20.1 and 12 more in the pin evidence |

## J4 · Ground access

GND to U1.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |

## J5 · Ground access

GND to U1.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |

## J7 · Ground access

GND to U1.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |

## J8 · Ground access

GND to U1.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |

## J12 · Reset

GND to U1. ~{RESET} to U7.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |
| 1 | ~{RESET} | J2.53 (F3), R20.2, U7.3 (A1) |

## J13 · External IRQ

EXTINT to U7. GND to U1.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EXTINT | J2.55 (F4), U7.4 (A2) |
| 2 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |

## J14 · PPS pair

U9 converts PPS to PPS_DIFF_P and PPS_DIFF_N with adjacent ground contacts.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 105 more in the pin evidence |
| 4 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.2, C10.2, C11.2, C12.2 and 105 more in the pin evidence |
| 3 | PPS_DIFF_N | U9.8 (DO-) |
| 2 | PPS_DIFF_P | U9.7 (DO+) |
