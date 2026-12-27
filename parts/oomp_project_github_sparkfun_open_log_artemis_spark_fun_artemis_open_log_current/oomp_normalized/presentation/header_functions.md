# Spark Fun Artemis Open Log · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Reset

ARTEMIS_~{RESET} to U8.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ARTEMIS_~{RESET} | C42.2, C44.1, J14.10 (~{RESET}), R28.1, S3.3 (2), S3.4 (2), U8.~RST (~{RST}) |

## J1 · Battery leads

GND to U1. V_BATT to U2.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C29.1, C30.1, C31.1, C32.2, C33.2 and 47 more in the pin evidence |
| 1 | V_BATT | C4.1, D1.A, J2.2 (+), U2.3 (VBAT) |

## J3 · Enable strap

GND to U1. VREG_EN to U3.

[Highlight B55](functional_blocks.html#B55) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C29.1, C30.1, C31.1, C32.2, C33.2 and 47 more in the pin evidence |
| 1 | VREG_EN | R2.1, U3.3 (EN), VE0.2 |

## J4 · ADC and UART

AD12/TX1 and AD13/RX1 share the row with AD11 and AD32.

[Highlight B56](functional_blocks.html#B56) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C2.1, C40.1, C41.1, C54.1, D6.A, J14.1 (VCC), Q2.2 (S), R24.2, R25.2, R45.2, R47.2, R49.2 and 5 more in the pin evidence |
| 1 | ARTEMIS_~{AD11} | U8.~AD11 (~{AD11(PDMDATA})) |
| 3 | ARTEMIS_~{AD12/TX1} | U8.~AD12 (~{AD12(PDMCLK/TX1})) |
| 2 | ARTEMIS_~{AD13/RX1} | U8.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 4 | ARTEMIS_~{AD32} | U8.~AD32 (~{AD32(SCCIO})) |
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C29.1, C30.1, C31.1, C32.2, C33.2 and 47 more in the pin evidence |

## J14 · SWD debug

ARTEMIS_SWDCK and ARTEMIS_SWDIO reach U8 with SWO and reset.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C40.1, C41.1, C54.1, D6.A, J4.5, Q2.2 (S), R24.2, R25.2, R45.2, R47.2, R49.2 and 5 more in the pin evidence |
| 4 | ARTEMIS_SWDCK | U8.SWDCK (D20(SWDCK/TX1)) |
| 2 | ARTEMIS_SWDIO | U8.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 10 | ARTEMIS_~{RESET} | C42.2, C44.1, J7.1, R28.1, S3.3 (2), S3.4 (2), U8.~RST (~{RST}) |
| 3 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C29.1, C30.1, C31.1, C32.2, C33.2 and 45 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C29.1, C30.1, C31.1, C32.2, C33.2 and 45 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C29.1, C30.1, C31.1, C32.2, C33.2 and 45 more in the pin evidence |
| 6 | SWO | U8.~AD33/SWO (~{AD33(SWO/32KHZ})) |
