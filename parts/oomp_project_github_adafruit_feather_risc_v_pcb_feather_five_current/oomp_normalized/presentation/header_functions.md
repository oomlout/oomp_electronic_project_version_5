# feather five · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J10 · Feather I²C and digital pins

The prefixed SCL and SDA signals share this row with digital pins, EN and supply contacts.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | /D13 | D3.2, U1.44 |
| 3 | +5V | C19.1, D1.1, J1.1, R4.1, U3.1, U4.1, U6.4 |
| 1 | +BATT | C20.1, D1.2, J2.1, U6.3 |
| 2 | /EN | R4.2, U3.3, U4.3 |
| 9 | /D6 | U1.42 |
| 10 | /D5 | U1.41 |
| 11 | /riscSCL | U1.40 |
| 12 | /riscSDA | U1.37 |
| 5 | /D12 | U1.36 |
| 6 | /D11 | U1.35 |
| 7 | /D10 | U1.34 |
| 8 | /D9 | U1.43 |

## J7 · SWD debug

Connect a debugger to clock and data · Exposes +3V3, GND, /M0_SWDIO, /M0_SWCLK, /M0_RST · connects to U5 SAMD21E

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C11.2, C13.1, C14.1, C18.2, C6.2, C8.1, D2.2, J8.1, J9.2, R10.1, R11.1, R6.1 and 10 more in the pin evidence |
| 3 | GND | C10.1, C11.1, C12.1, C13.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C3.2, C4.2 and 22 more in the pin evidence |
| 5 | GND | C10.1, C11.1, C12.1, C13.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C3.2, C4.2 and 22 more in the pin evidence |
| 2 | /M0_SWDIO | U5.32 |
| 4 | /M0_SWCLK | R10.2, U5.31 |
| 10 | /M0_RST | U5.26 |
| 6 | Net-(J7-Pad6) | — |
| 7 | Net-(J7-Pad7) | — |
| 8 | Net-(J7-Pad8) | — |
| 9 | Net-(J7-Pad9) | — |

## J8 · JTAG debug

Access the debug and test chain · Exposes +3V3, GND, /riscJTAG_TDI, /riscJTAG_TMS, /riscJTAG_TDO, /riscJTAG_TCK, /riscReset · connects to U5 SAMD21E / U1 E310-G000

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C11.2, C13.1, C14.1, C18.2, C6.2, C8.1, D2.2, J7.1, J9.2, R10.1, R11.1, R6.1 and 10 more in the pin evidence |
| 5 | GND | C10.1, C11.1, C12.1, C13.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C3.2, C4.2 and 22 more in the pin evidence |
| 3 | GND | C10.1, C11.1, C12.1, C13.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C3.2, C4.2 and 22 more in the pin evidence |
| 8 | /riscJTAG_TDI | U1.16, U5.17 |
| 2 | /riscJTAG_TMS | U1.15, U5.18 |
| 6 | /riscJTAG_TDO | U1.14, U5.15 |
| 4 | /riscJTAG_TCK | U1.13, U5.16 |
| 10 | /riscReset | D4.1, J9.1, R11.2, SW1.2, U5.13 |
| 9 | Net-(J8-Pad9) | — |
| 7 | Net-(J8-Pad7) | — |

## J9 · Feather data and analog pins

The prefixed MISO, MOSI and SCK signals share this row with RX, TX, reset and A0 through A5.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C11.2, C13.1, C14.1, C18.2, C6.2, C8.1, D2.2, J7.1, J8.1, R10.1, R11.1, R6.1 and 10 more in the pin evidence |
| 16 | GND | C10.1, C11.1, C12.1, C13.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C3.2, C4.2 and 22 more in the pin evidence |
| 4 | GND | C10.1, C11.1, C12.1, C13.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C3.2, C4.2 and 22 more in the pin evidence |
| 15 | /riscTX | U1.39, U5.20 |
| 14 | /riscRX | U1.38, U5.21 |
| 13 | /riscMISO | U1.29 |
| 12 | /riscMOSI | U1.28 |
| 11 | /riscSCK | U1.31 |
| 1 | /riscReset | D4.1, J8.10, R11.2, SW1.2, U5.13 |
| 10 | /A5 | U5.8 |
| 9 | /A4 | U5.7 |
| 8 | /A3 | U5.6 |
| 7 | /A2 | U5.5 |
| 6 | /A1 | U5.4 |
| 5 | /A0 | U5.3 |
| 3 | Net-(J9-Pad3) | — |
