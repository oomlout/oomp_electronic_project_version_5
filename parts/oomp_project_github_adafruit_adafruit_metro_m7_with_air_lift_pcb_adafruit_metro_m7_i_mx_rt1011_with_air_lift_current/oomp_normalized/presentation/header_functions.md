# Adafruit Metro M7 i MX RT1011 with Air Lift · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm the exact controller. The project names RT1011 while IC2 is IMX_RT1010.

## IOH0 · Upper digital I/O

SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.2, C6.2, C13.1, C18.1, C19.1, C20.1, C30.1, C31.1, C32.1, C33.1, C35.1, C37.1 and 38 more in the pin evidence |
| 10 | D8 | IC2.4 (GPIO_08) |
| 9 | D9 | IC2.5 (GPIO_07) |
| 8 | D10 | IC2.6 (GPIO_06) |
| 7 | D11 | IC2.8 (GPIO_05) |
| 6 | D12 | IC2.9 (GPIO_04) |
| 5 | D13 | IC2.10 (GPIO_03), R11.1 |
| 4 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C12.2, C13.2, C18.2, C19.2, C20.2, C21.1, C22.2 and 77 more in the pin evidence |
| 1 | SCL | CONN1.4 (SCL), ECC1.6 (SCL), IC2.11 (GPIO_02), R10.2 |
| 2 | SDA | CONN1.3 (SDA), ECC1.5 (SDA), IC2.12 (GPIO_01), R13.2 |

## AD0 · Analog inputs

Six analog-labelled contacts from the controller, numbered 0 to 5.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | IC2.58 (GPIO_AD_02) |
| 2 | A1 | IC2.59 (GPIO_AD_01) |
| 3 | A2 | IC2.60 (GPIO_AD_00) |
| 4 | A3 | IC2.55 (GPIO_AD_05) |
| 5 | A4 | IC2.47 (GPIO_AD_10) |
| 6 | A5 | IC2.49 (GPIO_AD_08) |

## IOL0 · Lower digital I/O

D2, D3, D4, D5, D6, D7, RXD, TXD reach the controller.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | IC2.79 (GPIO_13) |
| 5 | D3 | IC2.80 (GPIO_12) |
| 4 | D4 | IC2.76 (GPIO_SD_00) |
| 3 | D5 | IC2.75 (GPIO_SD_01) |
| 2 | D6 | IC2.74 (GPIO_SD_02) |
| 1 | D7 | IC2.1 (GPIO_11) |
| 8 | RXD | IC2.3 (GPIO_09), R9.2 |
| 7 | TXD | IC2.2 (GPIO_10), X6.34 (RXD0) |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C2.2, ICSP0.2, PC2.+, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | 3.3V | C3.2, C6.2, C13.1, C18.1, C19.1, C20.1, C30.1, C31.1, C32.1, C33.1, C35.1, C37.1 and 37 more in the pin evidence |
| 4 | 3.3V | C3.2, C6.2, C13.1, C18.1, C19.1, C20.1, C30.1, C31.1, C32.1, C33.1, C35.1, C37.1 and 37 more in the pin evidence |
| 6 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C12.2, C13.2, C18.2, C19.2, C20.2, C21.1, C22.2 and 76 more in the pin evidence |
| 7 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C12.2, C13.2, C18.2, C19.2, C20.2, C21.1, C22.2 and 76 more in the pin evidence |
| 8 | VIN | C12.1, PC1.+, R1.2, T2.1 (D), U1.3 (IN) |
| 1 | unconnected-(POWER0-Pad1) | — |
| 3 | ~{RESET} | IC2.22 (POR_B), IC4.2 (OUT), ICSP0.5, RESET0.B (S), RESET0.B' (S1), X2.10 (NRESET) |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.2, PC2.+, POWER0.5, TR1.2 (S), U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 6 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C12.2, C13.2, C18.2, C19.2, C20.2, C21.1, C22.2 and 77 more in the pin evidence |
| 1 | MISO | IC1.4 (Y), IC2.57 (GPIO_AD_03) |
| 4 | MOSI | IC2.56 (GPIO_AD_04), X6.13 (IO14/A2_6) |
| 3 | SCK | IC2.52 (GPIO_AD_06), X6.30 (IO18) |
| 5 | ~{RESET} | IC2.22 (POR_B), IC4.2 (OUT), POWER0.3, RESET0.B (S), RESET0.B' (S1), X2.10 (NRESET) |

## X2 · SWD programming

SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.2, C6.2, C13.1, C18.1, C19.1, C20.1, C30.1, C31.1, C32.1, C33.1, C35.1, C37.1 and 38 more in the pin evidence |
| 3 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C12.2, C13.2, C18.2, C19.2, C20.2, C21.1, C22.2 and 76 more in the pin evidence |
| 5 | GND | C2.1, C3.1, C5.1, C6.1, C7.2, C12.2, C13.2, C18.2, C19.2, C20.2, C21.1, C22.2 and 76 more in the pin evidence |
| 4 | SWCLK | IC2.45 (SWCLK) |
| 2 | SWDIO | IC2.44 (SWDIO) |
| 6 | SWO | IC2.48 (GPIO_AD_09) |
| 9 | unconnected-(X2-GNDDETECT-Pad9) | — |
| 7 | unconnected-(X2-KEY-Pad7) | — |
| 8 | unconnected-(X2-TDI-Pad8) | — |
| 10 | ~{RESET} | IC2.22 (POR_B), IC4.2 (OUT), ICSP0.5, POWER0.3, RESET0.B (S), RESET0.B' (S1) |

## JP1 · Switch control

Switch contact shared with the T2 gate in the VIN path.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWR_SWITCH | R7.1, SW1.B (P), T2.3 (G) |
