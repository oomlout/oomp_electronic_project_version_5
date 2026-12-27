# Spark Fun Thing Plus NINA B306 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C5.1, C8.1, C11.1, C12.1, C13.1, C15.1, C16.1, D1.VCC, I2C0.2, J2.27 (3.3V) and 13 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 62 more in the pin evidence |
| 3 | SWCLK | U2.11 (SWDCLK) |
| 2 | SWDIO | U2.15 (SWDIO) |
| 6 | ~{RESET} | C7.1, J2.28 (~{RESET}), S1.3 (2), S1.4 (2), U2.19 (~{RESET}) |

## J2 · Thing Plus I/O

IO42 and IO43 share J6. IO48, IO50 and IO52 reach J4. IO5 and IO7 are labelled from both serial perspectives.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C2.1, C3.1, C5.1, C8.1, C11.1, C12.1, C13.1, C15.1, C16.1, D1.VCC, I2C0.2, J3.1 and 13 more in the pin evidence |
| 11 | EN | R6.2, U3.3 (EN) |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 62 more in the pin evidence |
| 8 | IO1/GPIO1 | U2.1 (IO1) |
| 7 | IO2/GPIO2 | U2.2 (IO2) |
| 6 | IO3/GPIO3 | U2.3 (IO3) |
| 5 | IO4/GPIO4 | U2.4 (IO4) |
| 15 | IO5/NINA_RX/DEV_TX | U2.5 (IO5) |
| 14 | IO7/NINA_TX/DEV_RX | U2.7 (IO7) |
| 19 | IO17/A5 | U2.17 (IO17) |
| 20 | IO18/A4 | U2.18 (IO18) |
| 21 | IO20/A3 | U2.20 (IO20) |
| 23 | IO23/A1 | U2.23 (IO23) |
| 24 | IO24/A0 | U2.24 (IO24) |
| 4 | IO25/GPIO5 | U2.25 (IO25) |
| 22 | IO27/A2 | U2.27 (IO27) |
| 3 | IO35/GPIO6 | U2.35 (IO35) |
| 13 | IO38/FREE | U2.38 (IO38) |
| 2 | IO42/SCL | J6.4, R5.1, U2.42 (IO42), U5.7 (SCL), U6.P13 (SCL), U7.4 (SCK/SCL) |
| 1 | IO43/SDA | J6.3, R7.1, U2.43 (IO43), U5.8 (SDA), U6.P14 (SDA/SDI/SDO), U7.3 (SDI/SDA) |
| 9 | IO44/GPIO0 | U2.44 (IO44) |
| 16 | IO48/POCI | J4.7 (DAT0/SDO), U2.48 (QSPI_D1/IO48) |
| 17 | IO50/PICO | J4.3 (CMD/SDI), U2.50 (QSPI_D0/IO50) |
| 18 | IO52/SCK | J4.5 (CLK/SCK), U2.52 (QSPI_CLK/IO52) |
| 12 | V_BATT | C10.1, C14.1, J5.2 (+), Q1.3 (D), U4.3 (VBAT), U5.2 (CELL), U5.3 (VDD) |
| 10 | V_USB | C1.1, C9.1, CHG0.2, D3.A, FB1.1, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), Q1.1 (G), R3.2, U1.5 (VCC), U4.4 (VIN) |
| 26 | unconnected-(J2-AREF/NC-Pad26) | — |
| 28 | ~{RESET} | C7.1, J3.6, S1.3 (2), S1.4 (2), U2.19 (~{RESET}) |
