# Serial Controlled Motor Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Bridge A outputs

DNP row carries U2 AOUT1 and AOUT2.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AOUT1 | U2.2 (AOUT1) |
| 2 | AOUT2 | U2.3 (AOUT2) |

## J2 · Selectable serial bus

DNP row shares TX/SDA/MISO and RX/SCL/MOSI at U1. CLK_IN and SS_IN support SPI. Check mode and JP6.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CLK_IN | U1.28 (P0.6) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.-, C11.2, C12.- and 19 more in the pin evidence |
| 1 | RX_SCL_MOSI_IN | R8.2, U1.26 (P0.4) |
| 5 | SS_IN | U1.29 (P0.7) |
| 2 | TX_SDA_MISO_IN | R7.2, U1.27 (P0.5) |

## J3 · Bridge B outputs

DNP row carries U2 BOUT1 and BOUT2.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BOUT1 | U2.4 (BOUT1) |
| 2 | BOUT2 | U2.5 (BOUT2) |

## J4 · Expansion and configuration

DNP row has SDA_OUT, SCL_OUT, CONFIG_IN and CONFIG_OUT on U1. Check JP7 pull-ups.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CONFIG_IN | U1.11 (P3.1) |
| 5 | CONFIG_OUT | R3.1, U1.10 (P3.0) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.-, C11.2, C12.- and 19 more in the pin evidence |
| 3 | SCL_OUT | R5.2, U1.18 (P4.0) |
| 2 | SDA_OUT | R4.2, U1.19 (P4.1) |

## J5 · Bridge supply

Both DNP contacts share VIN with U2 and the regulator.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | C9.1, C10.+, C11.1, C12.+, U$3.1 (IN), U$3.3 (EN), U2.1 (VM) |
| 2 | VIN | C9.1, C10.+, C11.1, C12.+, U$3.1 (IN), U$3.3 (EN), U2.1 (VM) |

## J6 · Bridge return

Both DNP contacts share GND with U2.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.-, C11.2, C12.- and 18 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.-, C11.2, C12.- and 18 more in the pin evidence |

## J7 · Logic supply

DNP contact shares VCC with U2 logic. JP5 selects local regulator feed.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | J8.1 (VCC), JP5.2, JP6.2, JP7.2, R1.2, R2.2, U2.12 (VCC) |
