# sparkfun nrf52832 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, P26, P27 · connects to U2 NRF52832

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.1, C4.1, C5.1, C6.1, C7.2, C8.2, C9.1, C10.2, C11.1, C12.2 and 20 more in the pin evidence |
| 4 | Net-(J1-VCC) | JP1.1 |
| 3 | P26 | U2.38 (P0.26) |
| 2 | P27 | U2.39 (P0.27) |
| 5 | unconnected-(J1-CTS-Pad5) | — |
| 1 | unconnected-(J1-DTR-Pad1) | — |

## J2 · Digital I/O

Connect external digital inputs or outputs · Exposes P09, P10 · connects to U2 NRF52832

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | P09 | J4.11, JP2.2, U2.11 (P0.09/NFC1) |
| 1 | P10 | J4.12, JP3.2, U2.12 (P0.10/NFC2) |

## J3 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, P16, P17, P18, P19, P20, P22 and more · connects to U2 NRF52832 / J5 CORTEX_DEBUGPTH

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.1, C6.1, C7.2, C8.2, C9.1, C10.2, C11.1, C12.2 and 20 more in the pin evidence |
| 17 | P16 | U2.19 (P0.16) |
| 16 | P17 | U2.20 (P0.17) |
| 15 | P18 | J5.6 (SWO/TDO), U2.21 (P0.18) |
| 14 | P19 | U2.22 (P0.19) |
| 13 | P20 | U2.23 (P0.20) |
| 12 | P22 | U2.27 (P0.22) |
| 11 | P23 | U2.28 (P0.23) |
| 10 | P24 | U2.29 (P0.24) |
| 9 | P25 | U2.37 (P0.25) |
| 8 | P28 | U2.40 (P0.28/AIN4) |
| 7 | P29 | U2.41 (P0.29/AIN5) |
| 6 | P30 | U2.42 (P0.30/AIN6) |
| 5 | P31 | U2.43 (P0.31/AIN7) |
| 3 | VDD | C2.1, C15.1, C16.1, C17.1, D1.A, J4.3, J5.1 (VCC), JP1.2, R1.2, U1.5 (OUT), U2.13 (VDD), U2.36 (VDD) and 1 more in the pin evidence |
| 2 | VIN | C1.1, J4.2, U1.1 (IN), U1.3 (EN) |
| 4 | ~{RESET} | J5.10 (~{RESET}), SW1.1, SW1.2, U2.24 (P0.21/RESET) |

## J4 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, P00, P01, P02, P03, P04, P05 and more · connects to U2 NRF52832 / JP4 XL1

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.1, C6.1, C7.2, C8.2, C9.1, C10.2, C11.1, C12.2 and 20 more in the pin evidence |
| 4 | P00 | JP4.2, U2.2 (P0.00/XL1) |
| 5 | P01 | JP5.2, U2.3 (P0.01/XL2) |
| 6 | P02 | U2.4 (P0.02/AIN0) |
| 7 | P03 | U2.5 (P0.03/AIN1) |
| 8 | P04 | U2.6 (P0.04/AIN2) |
| 9 | P05 | U2.7 (P0.05/AIN3) |
| 10 | P08 | U2.10 (P0.08) |
| 11 | P09 | J2.2, JP2.2, U2.11 (P0.09/NFC1) |
| 12 | P10 | J2.1, JP3.2, U2.12 (P0.10/NFC2) |
| 13 | P11 | U2.14 (P0.11) |
| 14 | P12 | U2.15 (P0.12) |
| 15 | P13 | U2.16 (P0.13) |
| 16 | P14 | U2.17 (P0.14) |
| 17 | P15 | U2.18 (P0.15) |
| 3 | VDD | C2.1, C15.1, C16.1, C17.1, D1.A, J3.3, J5.1 (VCC), JP1.2, R1.2, U1.5 (OUT), U2.13 (VDD), U2.36 (VDD) and 1 more in the pin evidence |
| 2 | VIN | C1.1, J3.2, U1.1 (IN), U1.3 (EN) |
