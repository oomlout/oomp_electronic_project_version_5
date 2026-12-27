# Adafruit Metro ESP32 S2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## IOH0 · Upper digital I/O

SCL and SDA share the row with D13, D14, D15, D16, D21 and ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), POWER0.2, POWER0.4, R1.1 and 7 more in the pin evidence |
| 10 | D13 | U3.16 (IO13) |
| 9 | D14 | U3.17 (IO14) |
| 8 | D15 | U3.18 (IO15) |
| 7 | D16 | U3.19 (IO16) |
| 6 | D21 | U3.24 (IO21) |
| 4 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 62 more in the pin evidence |
| 1 | SCL | CONN1.4 (SCL), IC2.8 (SCL), R1.3 (1), U3.28 (IO34) |
| 2 | SDA | CONN1.3 (SDA), IC2.7 (SDA), R1.4 (1), U3.27 (IO33) |
| 5 | TMS_D42 | R9.2, U3.36 (IO42/TMS), X2.2 (SWDIO) |

## AD0 · Analog inputs

Six analog-labelled contacts from the controller, numbered 0 to 5.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AD0 | U3.20 (IO17/DAC1) |
| 2 | AD1 | U3.21 (IO18/DAC2) |
| 3 | AD2 | U3.4 (IO1) |
| 4 | AD3 | U3.5 (IO2) |
| 5 | AD4 | U3.6 (IO3) |
| 6 | AD5 | U3.7 (IO4) |

## IOL0 · Lower digital I/O

D5, D6, D7, D8, D9, D10, D11, D12 reach the controller.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D5 | U3.8 (IO5) |
| 7 | D6 | U3.9 (IO6) |
| 6 | D7 | U3.10 (IO7) |
| 5 | D8 | U3.11 (IO8) |
| 4 | D9 | U3.12 (IO9) |
| 3 | D10 | U3.13 (IO10) |
| 2 | D11 | U3.14 (IO11) |
| 1 | D12 | U3.15 (IO12) |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. VHIGH is also available.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), IOH0.3, R1.1, R1.5 (2) and 6 more in the pin evidence |
| 4 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), IOH0.3, R1.1, R1.5 (2) and 6 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 61 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 61 more in the pin evidence |
| 3 | RESET | C14.1, ICSP0.5, R1.8 (2), SW3.2 (S), U3.41 (EN), X2.10 (NRESET) |
| 5 | VHIGH | C11.1, D4.C, ICSP0.2, Q1.2 (S), R12.2, U4.1 (IN) |
| 8 | VIN | C12.1, D1.C, PC1.+, R15.2, U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 62 more in the pin evidence |
| 1 | MISO | U3.31 (IO37) |
| 4 | MOSI | U3.29 (IO35) |
| 5 | RESET | C14.1, POWER0.3, R1.8 (2), SW3.2 (S), U3.41 (EN), X2.10 (NRESET) |
| 3 | SCK | U3.30 (IO36) |
| 2 | VHIGH | C11.1, D4.C, POWER0.5, Q1.2 (S), R12.2, U4.1 (IN) |

## X2 · JTAG debug

TCK, TDI, TDO and TMS_D42 reach U3 with RESET, 3.3V and ground.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), IOH0.3, POWER0.2, POWER0.4 and 7 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 10 | RESET | C14.1, ICSP0.5, POWER0.3, R1.8 (2), SW3.2 (S), U3.41 (EN) |
| 4 | TCK | U3.33 (IO39/TCK) |
| 8 | TDI | U3.35 (IO41/TDI) |
| 6 | TDO | U3.34 (IO40/TDO) |
| 2 | TMS_D42 | IOH0.5, R9.2, U3.36 (IO42/TMS) |

## JP2 · Serial console

RXD0 and TXD0 go to the ESP32 module.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RXD0 | U3.38 (RXD0) |
| 1 | TXD0 | U3.37 (TXD0) |
