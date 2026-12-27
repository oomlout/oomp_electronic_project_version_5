# Spark Fun Nano Beacon Lite Board IN100 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RX/IO0, TX/IO1, VCC · connects to U1 IN100

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BT1.GND (-), C1.2, C2.2, C3.2, E1.GND, J3.1, PWR0.1, RST0.3 (2), RST0.4 (2), U1.19 (GND), Y1.2 (GND), Y1.4 (GND) |
| 3 | RX/IO0 | U1.8 (RX/GPIO0) |
| 2 | TX/IO1 | U1.9 (TX/GPIO1) |
| 4 | VCC | BT1.PWR@1 (+), BT1.PWR@2 (+), BUS0.1, C1.1, C2.1, D1.A, R2.1, U1.13 (VDDQ), U1.17 (VCC) |
| 1 | unconnected-(J1-Pad1) | — |
| 5 | unconnected-(J1-Pad5) | — |

## J2 · Digital I/O

Connect external digital inputs or outputs · Exposes IO4, IO5, IO6, IO7, SW0, SW1 · connects to U1 IN100 / BUS0 JUMPER-SMT_3_1-NC_TRACE_SILK

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | IO4 | U1.12 (MGPIO4) |
| 3 | IO5 | U1.5 (MGPIO5) |
| 2 | IO6 | U1.4 (MGPIO6) |
| 1 | IO7 | U1.3 (MGPIO7) |
| 5 | SW0 | BUS0.3, U1.6 (SW0) |
| 6 | SW1 | U1.7 (SW1) |
