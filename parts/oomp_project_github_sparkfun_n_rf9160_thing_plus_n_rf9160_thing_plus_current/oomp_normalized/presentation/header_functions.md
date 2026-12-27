# n RF9160 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Thing Plus controls

D2 to D8 and the SDA/SCL pair reach U1. J10 shares the bus. Check EN, VBAT and VCC_5V0.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | P0.00/D4 | U1.95 (P0.00) |
| 7 | P0.01/D5 | U1.96 (P0.01) |
| 6 | P0.02/D6 | U1.97 (P0.02) |
| 5 | P0.03/D7 | D3.C, U1.99 (P0.03) |
| 4 | P0.04/D8 | U1.100 (P0.04) |
| 12 | P0.26/SDA | U1.83 (P0.26), J10.3, R17.1, U8.6 (SDA), U12.4 (SDA/SDI/SDO) |
| 11 | P0.27/SCL | U1.84 (P0.27), J10.4, R18.1, U8.7 (SCL), U12.1 (SCL/SPC) |
| 10 | P0.29/D2 | U1.87 (P0.29), JMP1.P$2 (2) |
| 9 | P0.30/D3 | U1.88 (P0.30) |
| 1 | VBAT | J5.2 (+), Q2.4 (S), Q3.3 (D), R10.2, U2.3 (VBAT) |
| 3 | VCC_5V0 | D5.C |
| 2 | ~{EN} | Q5.1 (G), R19.2 |

## J3 · Thing Plus signals

A0 through A5, SCK, COPI, CIPO, RX and TX reach U1. Check MODE/WAKE, reset and NRF_PS_EN.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C4.1, C5.1, R14.2, U3.1 (VOUT), U3.10 (FB), C3.1, C8.1, C10.1, J8.1 (VCC), R9.2, R11.2, U1.102 (VDD) and 11 more in the pin evidence |
| 4 | GND | C4.2, C5.2, C6.2, C7.2, C11.2, C13.2, C14.2, C15.2, C16.2, J1.GND, J1.GND2 (GND), J1.SHLD1 (SHLD) and 133 more in the pin evidence |
| 3 | MODE/WAKE | U9.4 (A1), Q4.1 (G), R13.2, SW2.3 (2), SW2.4 (2) |
| 5 | P0.13/A0 | U1.23 (P0.13/AIN0) |
| 6 | P0.14/A1 | U1.24 (P0.14/AIN1) |
| 7 | P0.15/A2 | U1.25 (P0.15/AIN2) |
| 8 | P0.16/A3 | U1.26 (P0.16/AIN3) |
| 9 | P0.17/A4 | U1.28 (P0.17/AIN4) |
| 10 | P0.18/A5 | U1.29 (P0.18/AIN5) |
| 11 | P0.19/SCK | U1.30 (P0.19/AIN6) |
| 12 | P0.21/COPI | U1.37 (P0.21/TRACECLK) |
| 13 | P0.22/CIPO | U1.38 (P0.22/TRACEDATA0) |
| 14 | P0.23/RX | U1.39 (P0.23/TRACEDATA1) |
| 15 | P0.24/TX | U1.40 (P0.24/TRACEDATA2) |
| 16 | P0.31/NRF_PS_EN | JMP2.P$3 (3), U1.89 (P0.31) |
| 1 | ~{RESET} | SW1.1, SW1.2 (1), U1.32 (NRESET) |

## J8 · SWD debug

SWCLK and SWDIO reach U1 alongside 3.3V and ground.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C4.1, C5.1, J3.2, R14.2, U3.1 (VOUT), U3.10 (FB), C3.1, C8.1, C10.1, R9.2, R11.2, U1.102 (VDD) and 11 more in the pin evidence |
| 3 | GND | C4.2, C5.2, C6.2, C7.2, C11.2, C13.2, C14.2, C15.2, C16.2, J1.GND, J1.GND2 (GND), J1.SHLD1 (SHLD) and 131 more in the pin evidence |
| 5 | GND | C4.2, C5.2, C6.2, C7.2, C11.2, C13.2, C14.2, C15.2, C16.2, J1.GND, J1.GND2 (GND), J1.SHLD1 (SHLD) and 131 more in the pin evidence |
| 9 | GND | C4.2, C5.2, C6.2, C7.2, C11.2, C13.2, C14.2, C15.2, C16.2, J1.GND, J1.GND2 (GND), J1.SHLD1 (SHLD) and 131 more in the pin evidence |
| 4 | SWCLK | TP2.TP, U1.33 (SWDCLK) |
| 2 | SWDIO | TP1.TP, U1.34 (SWDIO) |
| 6 | unconnected-(J8-SWO-Pad6) | — |
| 10 | unconnected-(J8-~{RST}-Pad10) | — |
