# nrf52840 breakout mdbt50q · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J12 · Battery access

Access the battery connections · Exposes GND, V_BATT

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 40 more in the pin evidence |
| 2 | V_BATT | C6.1, D4.A, J1.2 (+), U2.3 (VBAT) |

## J14 · Ground access

Connect the common return · Exposes GND

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 39 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 39 more in the pin evidence |

## J5 · Digital I/O

Connect external digital inputs or outputs · Exposes P0.15, P0.17 · connects to U1 MDBT50Q

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | P0.15 | U1.39 (P0.15) |
| 2 | P0.17 | U1.41 (P0.17) |

## J7 · Digital I/O

Connect external digital inputs or outputs · Exposes P0.09/NFC1, P0.10/NFC2, P0.19, P0.20, P0.21, P0.22, P0.23 · connects to U1 MDBT50Q

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | P0.09/NFC1 | C11.1, U1.52 (P0.09(NFC1)) |
| 1 | P0.10/NFC2 | C10.1, U1.54 (P0.10(NFC2)) |
| 7 | P0.19 | U1.42 (P0.19) |
| 6 | P0.20 | U1.44 (P0.20) |
| 5 | P0.21 | U1.43 (P0.21) |
| 4 | P0.22 | U1.46 (P0.22) |
| 3 | P0.23 | U1.45 (P0.23) |

## J9 · Ground access

Connect the common return · Exposes GND

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 34 more in the pin evidence |

## J13 · Ground access

Connect the common return · Exposes GND

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 10 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 29 more in the pin evidence |

## J2 · Analog signals + Digital I/O

Exposes 3.3V, GND, P0.02/AIN0, P0.03/AIN1, P0.04/AIN2, P0.05/AIN3, P0.28/AIN4 and more · connects to U1 MDBT50Q / J8 CORTEX_DEBUG_PTH

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3.3V | C1.1, C2.1, C4.1, C9.1, J3.2, J8.1 (VCC), R4.2, R7.2, R8.2, R9.2, R10.2, U1.28 (VDD) and 2 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, D1.C and 40 more in the pin evidence |
| 1 | P0.02/AIN0 | U1.11 (P0.02(AIN0)) |
| 2 | P0.03/AIN1 | U1.9 (P0.03(AIN1)) |
| 8 | P0.04/AIN2 | U1.20 (P0.04(AIN2)) |
| 7 | P0.05/AIN3 | U1.21 (P0.05(AIN3)) |
| 6 | P0.28/AIN4 | U1.13 (P0.28(AIN4)) |
| 5 | P0.29/AIN5 | U1.10 (P0.29(AIN5)) |
| 4 | P0.30/AIN6 | U1.14 (P0.30(AIN6)) |
| 3 | P0.31/AIN7 | U1.12 (P0.31(AIN7)) |
| 12 | VIN | C8.1, D3.C, D4.C, S2.3 (S), U3.1 (IN) |
| 10 | ~{RESET} | J8.10 (~{RESET}), R4.1, S1.2, U1.40 (P0.18(NRESET)) |

## J4 · SWD debug

Connect a debugger to clock and data · Exposes SWDCLK, SWDIO · connects to J8 CORTEX_DEBUG_PTH / U1 MDBT50Q

[Highlight B32](functional_blocks.html#B32) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SWDCLK | J8.4 (SWDCLK/TCK), U1.53 (SWDCLK) |
| 1 | SWDIO | J8.2 (SWDIO/TMS), U1.51 (SWDIO) |
