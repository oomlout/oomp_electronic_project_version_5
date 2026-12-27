# Spectacle Audio Output Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Decoder USB

USBN/USBP meet VS1000 U5 with 1M bias to 3.3V via R27/28.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | USBN | R27.1, U5.36 (USBN) |
| 2 | USBP | R28.1, U5.35 (USBP) |

## J1 · Serial test

No-pop row connects U1 RXI and TXO with two returns and two open pads.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C23.2, C24.2, D1.3, D2.C, D3.C, D4.3 and 44 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C23.2, C24.2, D1.3, D2.C, D3.C, D4.3 and 44 more in the pin evidence |
| 4 | RXI | U1.21 (P0.4) |
| 5 | TXO | U1.22 (P0.5) |
| 3 | unconnected-(J1-Pad3) | — |
| 6 | unconnected-(J1-Pad6) | — |

## J2 · SWD programming

Access CY8C4146LQI-S422 U1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, JP1.2, R1.2, R5.2, U1.27 (VDD), U2.5 (OUT), C9.1, R27.2, R28.2, U4.3 (~{WP(D2})) and 2 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C23.2, C24.2, D1.3, D2.C, D3.C, D4.3 and 45 more in the pin evidence |
| 4 | SWD_CLK | U1.12 (P3.3) |
| 5 | SWD_DATA | U1.11 (P3.2) |
| 3 | XRES | R1.1, SW1.1, U1.24 (XRES) |
