# Adafruit Metro RP2040 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## IOH0 · Upper digital I/O

SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.2, C6.2, C10.1, C11.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1, C22.1, C23.1 and 26 more in the pin evidence |
| 10 | D8 | IC2.11 (GPIO8) |
| 9 | D9 | IC2.12 (GPIO9) |
| 8 | D10 | IC2.13 (GPIO10) |
| 7 | D11 | IC2.14 (GPIO11) |
| 6 | D12 | IC2.15 (GPIO12) |
| 5 | D13 | IC2.16 (GPIO13), R11.1 |
| 4 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 52 more in the pin evidence |
| 1 | SCL | CONN1.4 (SCL), IC2.28 (GPIO17), R10.2 |
| 2 | SDA | CONN1.3 (SDA), IC2.27 (GPIO16), R13.2 |

## AD0 · Analog inputs

A0 to A3 plus digital D24 and D25 go to IC2.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | IC2.38 (GPIO26/AD0) |
| 2 | A1 | IC2.39 (GPIO27/AD1) |
| 3 | A2 | IC2.40 (GPIO28/AD2) |
| 4 | A3 | IC2.41 (GPIO29/AD3) |
| 5 | D24 | IC2.36 (GPIO24) |
| 6 | D25 | IC2.37 (GPIO25) |

## IOL0 · Lower digital I/O

SW4 swaps RXD and TXD between D0 and D1. D2 to D7 reach the controller directly.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | IC2.4 (GPIO2) |
| 5 | D3 | IC2.5 (GPIO3) |
| 4 | D4 | IC2.6 (GPIO4) |
| 3 | D5 | IC2.7 (GPIO5) |
| 2 | D6 | IC2.8 (GPIO6) |
| 1 | D7 | IC2.9 (GPIO7) |
| 8 | RXD | SW4.P1 |
| 7 | TXD | SW4.P2 |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C2.2, ICSP0.2, PC2.+, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | 3.3V | C3.2, C6.2, C10.1, C11.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1, C22.1, C23.1 and 25 more in the pin evidence |
| 4 | 3.3V | C3.2, C6.2, C10.1, C11.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1, C22.1, C23.1 and 25 more in the pin evidence |
| 6 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 51 more in the pin evidence |
| 7 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 51 more in the pin evidence |
| 8 | VIN | C12.1, PC1.+, R1.2, T2.3 (D), U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |
| 3 | ~{RESET} | IC2.26 (/RUN), ICSP0.5, R21.2, SW2.2 (S), SWD0.10 (NRESET) |

## SWD0 · SWD programming

SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.2, C6.2, C10.1, C11.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1, C22.1, C23.1 and 26 more in the pin evidence |
| 3 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 49 more in the pin evidence |
| 5 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 49 more in the pin evidence |
| 7 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 49 more in the pin evidence |
| 9 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 49 more in the pin evidence |
| 4 | SWCLK | DEBUG0.1, IC2.24 (SWCLK) |
| 2 | SWDIO | DEBUG0.3, IC2.25 (SWDIO) |
| 6 | unconnected-(SWD0-SWO-Pad6) | — |
| 8 | unconnected-(SWD0-TDI-Pad8) | — |
| 10 | ~{RESET} | IC2.26 (/RUN), ICSP0.5, POWER0.3, R21.2, SW2.2 (S) |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint. X1 shares the bus.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 6 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C10.2, C11.2, C12.2, C13.2, C14.1, C15.1, C16.2 and 52 more in the pin evidence |
| 1 | MISO/SDIO_DAT0 | IC2.31 (GPIO20), X1.7 (DATA_OUT) |
| 4 | MOSI/SDIO_CMD | IC2.30 (GPIO19), X1.3 (DATA_IN) |
| 3 | SCK/SDIO_CLK | IC2.29 (GPIO18), X1.5 (SCLK) |
| 5 | ~{RESET} | IC2.26 (/RUN), POWER0.3, R21.2, SW2.2 (S), SWD0.10 (NRESET) |

## JP1 · Switch control

Switch contact shared with the T2 gate in the VIN path.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWR_SWITCH | R7.1, SW1.B (P), T2.1 (G) |
