# picodvi · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J2 · UART serial + SWD debug

Exposes GND, /SWCLK, /SWDIO, /UART_RX, /UART_TX · connects to U1 RP2040

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C10.2, C11.2, C12.2, C13.2, C2.2, C22.2, C23.2, C24.2, C3.2, C4.2, C5.2 and 29 more in the pin evidence |
| 4 | /SWCLK | U1.24 |
| 3 | /SWDIO | U1.25 |
| 1 | /UART_RX | U1.28 |
| 2 | /UART_TX | U1.27 |

## J3 · PMOD port 1

Eight PMOD1 signal lines reach the RP2040 alongside two supply and two ground contacts.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +3V3 | C1.1, C11.1, C13.1, C2.1, C22.1, C23.1, C4.1, C6.1, C9.1, J4.12, J4.11, R1.1 and 14 more in the pin evidence |
| 12 | +3V3 | C1.1, C11.1, C13.1, C2.1, C22.1, C23.1, C4.1, C6.1, C9.1, J4.12, J4.11, R1.1 and 14 more in the pin evidence |
| 9 | GND | C1.2, C10.2, C11.2, C12.2, C13.2, C2.2, C22.2, C23.2, C24.2, C3.2, C4.2, C5.2 and 28 more in the pin evidence |
| 10 | GND | C1.2, C10.2, C11.2, C12.2, C13.2, C2.2, C22.2, C23.2, C24.2, C3.2, C4.2, C5.2 and 28 more in the pin evidence |
| 8 | /PMOD1_7 | U1.41 |
| 7 | /PMOD1_3 | U1.37 |
| 6 | /PMOD1_6 | U1.40 |
| 5 | /PMOD1_2 | U1.36 |
| 4 | /PMOD1_5 | U1.39 |
| 3 | /PMOD1_1 | U1.35 |
| 2 | /PMOD1_4 | U1.38 |
| 1 | /PMOD1_0 | U1.34 |

## J4 · PMOD port 0

Eight PMOD0 signal lines reach the RP2040 alongside two supply and two ground contacts.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | +3V3 | C1.1, C11.1, C13.1, C2.1, C22.1, C23.1, C4.1, C6.1, C9.1, J3.11, J3.12, R1.1 and 14 more in the pin evidence |
| 11 | +3V3 | C1.1, C11.1, C13.1, C2.1, C22.1, C23.1, C4.1, C6.1, C9.1, J3.11, J3.12, R1.1 and 14 more in the pin evidence |
| 10 | GND | C1.2, C10.2, C11.2, C12.2, C13.2, C2.2, C22.2, C23.2, C24.2, C3.2, C4.2, C5.2 and 28 more in the pin evidence |
| 9 | GND | C1.2, C10.2, C11.2, C12.2, C13.2, C2.2, C22.2, C23.2, C24.2, C3.2, C4.2, C5.2 and 28 more in the pin evidence |
| 1 | /PMOD0_0 | U1.2 |
| 2 | /PMOD0_4 | U1.6 |
| 3 | /PMOD0_1 | U1.3 |
| 4 | /PMOD0_5 | U1.7 |
| 5 | /PMOD0_2 | U1.4 |
| 6 | /PMOD0_6 | U1.8 |
| 7 | /PMOD0_3 | U1.5 |
| 8 | /PMOD0_7 | U1.9 |

## J6 · Supply input

Feed the input rail · Exposes GND, VBUS

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C10.2, C11.2, C12.2, C13.2, C2.2, C22.2, C23.2, C24.2, C3.2, C4.2, C5.2 and 29 more in the pin evidence |
| 1 | VBUS | C24.1, C7.1, J1.1, J5.18, R8.1, R9.1, U2.1, U2.3 |
