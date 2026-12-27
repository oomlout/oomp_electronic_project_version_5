# Spark Fun Lo Ra Serial 868 MHz 1 W · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U4 band. E19-915M30S value contradicts 868 MHz title and device.

## J6 · Analog access

A0 to U2. A1 to U2.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A0 | TP12.1, U2.3 (PA02(AIN0/DAC)) |
| 1 | A1 | TP13.1, U2.7 (PB08(AIN2/SER4:0/TC4:0)) |

## J4 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C4.2, C12.1, C14.1, C15.1, D1.A, D4.A, D5.A, D7.A, D8.A, J1.2, JP9.2 and 14 more in the pin evidence |
| 3 | GND | C3.2, C4.1, C5.2, C7.-, C8.C (-), C12.2, C13.2, C14.2, C15.2, C16.1, C19.2, D6.1 and 38 more in the pin evidence |
| 5 | GND | C3.2, C4.1, C5.2, C7.-, C8.C (-), C12.2, C13.2, C14.2, C15.2, C16.1, C19.2, D6.1 and 38 more in the pin evidence |
| 9 | GND | C3.2, C4.1, C5.2, C7.-, C8.C (-), C12.2, C13.2, C14.2, C15.2, C16.1, C19.2, D6.1 and 38 more in the pin evidence |
| 10 | SAMD_~{RESET} | R10.1, S3.1, S3.2 (1), TP5.1, U2.40 (~{RESET}) |
| 4 | SWCLK | TP4.1, U2.45 (PA30(SWCLK/SER1:2+)) |
| 2 | SWDIO | TP3.1, U2.46 (PA31(SWDIO/SER1:3+)) |
| 6 | unconnected-(J4-SWO-Pad6) | — |
