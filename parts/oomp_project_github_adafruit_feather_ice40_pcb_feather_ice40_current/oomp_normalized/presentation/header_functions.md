# feather ice40 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J10 · Feather I²C and digital pins

The prefixed SCL and SDA signals share this row with digital pins, EN and supply contacts.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +5V | C19.1, D1.1, J1.1, R4.1, U3.1, U4.1, U6.4 |
| 1 | +BATT | C20.1, D1.2, J2.1, U6.3 |
| 2 | /EN | R4.2, U3.3, U4.3 |
| 4 | /D13 | D3.2, U1.13 |
| 9 | /D6 | U1.6 |
| 10 | /D5 | U1.44 |
| 5 | /D12 | U1.12 |
| 6 | /D11 | U1.11 |
| 7 | /D10 | U1.10 |
| 8 | /D9 | U1.9 |
| 12 | /iceSDA | U1.42 |
| 11 | /iceSCL | U1.43 |

## J7 · SWD debug

Connect a debugger to clock and data · Exposes +3V3, GND, /M0_SWDIO, /M0_SWCLK, /M0_RST · connects to U5 SAMD21E

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C1.1, C14.1, C18.2, C2.1, C4.1, D2.2, D4.3, J9.2, R1.1, R10.1, R3.1, R6.1 and 12 more in the pin evidence |
| 3 | GND | C1.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C4.2, C5.2, C6.2, C7.2, C8.2 and 16 more in the pin evidence |
| 5 | GND | C1.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C4.2, C5.2, C6.2, C7.2, C8.2 and 16 more in the pin evidence |
| 2 | /M0_SWDIO | U5.32 |
| 4 | /M0_SWCLK | R10.2, U5.31 |
| 10 | /M0_RST | U5.26 |
| 6 | Net-(J7-Pad6) | — |
| 7 | Net-(J7-Pad7) | — |
| 8 | Net-(J7-Pad8) | — |
| 9 | Net-(J7-Pad9) | — |

## J8 · FPGA configuration SPI

configMOSI, configMISO, configSCK and configSS expose the configuration interface.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | /configMOSI | U1.17, U5.17 |
| 3 | /configSS | U1.16, U5.19 |
| 2 | /configSCK | U1.15, U5.18 |
| 1 | /configMISO | U1.14, U5.20 |

## J9 · Feather data and analog pins

The prefixed MISO, MOSI and SCK signals share this row with RX, TX, reset and A0 through A5.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, C14.1, C18.2, C2.1, C4.1, D2.2, D4.3, J7.1, R1.1, R10.1, R3.1, R6.1 and 12 more in the pin evidence |
| 4 | GND | C1.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C4.2, C5.2, C6.2, C7.2, C8.2 and 16 more in the pin evidence |
| 16 | GND | C1.2, C14.2, C16.2, C18.1, C19.2, C2.2, C20.2, C4.2, C5.2, C6.2, C7.2, C8.2 and 16 more in the pin evidence |
| 10 | /A5 | U5.8 |
| 13 | /iceMISO | U1.28 |
| 12 | /iceMOSI | U1.27 |
| 11 | /iceSCK | U1.26 |
| 14 | /iceRX | U1.35 |
| 15 | /iceTX | U1.36 |
| 1 | /iceReset | R1.2, SW1.2, U1.8, U5.22 |
| 9 | /A4 | U5.7 |
| 8 | /A3 | U5.6 |
| 7 | /A2 | U5.5 |
| 6 | /A1 | U5.4 |
| 5 | /A0 | U5.3 |
| 3 | Net-(J9-Pad3) | — |
