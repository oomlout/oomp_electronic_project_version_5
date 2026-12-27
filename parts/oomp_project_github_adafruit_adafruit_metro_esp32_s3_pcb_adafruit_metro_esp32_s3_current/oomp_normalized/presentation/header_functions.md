# Adafruit Metro ESP32 S3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## IOH0 · Upper digital I/O

SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), POWER0.2, POWER0.4, R1.2 and 8 more in the pin evidence |
| 10 | D8 | U5.12 (IO8) |
| 9 | D9 | U5.17 (IO9) |
| 8 | D10 | U5.18 (IO10) |
| 7 | D11 | U5.19 (IO11) |
| 6 | D12 | U5.20 (IO12) |
| 5 | D13 | R9.2, U5.21 (IO13) |
| 4 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 60 more in the pin evidence |
| 1 | SCL | CONN1.4 (SCL), R5.1, U5.25 (IO48), X3.7 (SCL) |
| 2 | SDA | CONN1.3 (SDA), R7.1, U5.24 (IO47), X3.8 (SDA) |

## AD0 · Analog inputs

Six analog-labelled contacts from the controller, numbered 0 to 5.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AD0 | U5.22 (IO14) |
| 2 | AD1 | U5.8 (IO15) |
| 3 | AD2 | U5.9 (IO16) |
| 4 | AD3 | U5.10 (IO17) |
| 5 | AD4 | U5.11 (IO18) |
| 6 | AD5 | U5.39 (IO1) |

## IOL0 · Lower digital I/O

D2, D3, D4, D5, D6, D7, TDI_RX, TDO_TX reach the controller. RX and TX share JTAG.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | U5.38 (IO2) |
| 5 | D3 | U5.15 (IO3) |
| 4 | D4 | U5.4 (IO4) |
| 3 | D5 | U5.5 (IO5) |
| 2 | D6 | U5.6 (IO6) |
| 1 | D7 | U5.7 (IO7) |
| 7 | TDI_RX | U5.34 (IO41/TDI), X2.8 (TDI) |
| 8 | TDO_TX | U5.33 (IO40/TDO), X2.6 (SWO) |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. VHIGH is also available.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), IOH0.3, R1.2, R5.2 and 7 more in the pin evidence |
| 4 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), IOH0.3, R1.2, R5.2 and 7 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 3 | RESET | C14.1, ICSP0.5, R1.1, SW3.2 (S), U5.3 (EN), X2.10 (NRESET) |
| 5 | VHIGH | C11.1, D4.C, ICSP0.2, Q1.2 (S), R12.2, U4.1 (IN) |
| 8 | VIN | C12.1, D1.C, PC1.+, R15.2, U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |

## X2 · JTAG debug

U5 TMS and TCK share MOSI and SCK. TDI_RX and TDO_TX share IOL0. Check SPI activity before debugging.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, C5.1, C7.1, C10.1, C13.1, C17.1, C18.1, CONN1.2 (V+), IOH0.3, POWER0.2, POWER0.4 and 8 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 57 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 57 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 57 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 57 more in the pin evidence |
| 2 | MOSI | ICSP0.4, U5.35 (IO42/TMS), X6.3 (DATA_IN) |
| 10 | RESET | C14.1, ICSP0.5, POWER0.3, R1.1, SW3.2 (S), U5.3 (EN) |
| 4 | SCK | ICSP0.3, U5.32 (IO39/TCK), X6.5 (SCLK) |
| 8 | TDI_RX | IOL0.7, U5.34 (IO41/TDI) |
| 6 | TDO_TX | IOL0.8, U5.33 (IO40/TDO) |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 60 more in the pin evidence |
| 1 | MISO | U5.23 (IO21), X6.7 (DATA_OUT) |
| 4 | MOSI | U5.35 (IO42/TMS), X2.2 (SWDIO), X6.3 (DATA_IN) |
| 5 | RESET | C14.1, POWER0.3, R1.1, SW3.2 (S), U5.3 (EN), X2.10 (NRESET) |
| 3 | SCK | U5.32 (IO39/TCK), X2.4 (SWDCLK), X6.5 (SCLK) |
| 2 | VHIGH | C11.1, D4.C, POWER0.5, Q1.2 (S), R12.2, U4.1 (IN) |

## JP2 · Serial console

RXD0 and TXD0 go to the ESP32 module.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RXD0 | U5.36 (RXD0) |
| 1 | TXD0 | U5.37 (TXD0) |
