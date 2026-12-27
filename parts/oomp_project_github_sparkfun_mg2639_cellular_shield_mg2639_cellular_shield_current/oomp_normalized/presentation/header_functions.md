# MG2639 Cellular Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Modem audio

EAR_L to U3. GND to U1. MIC_N0 to U3. MIC_P0 to U3. MIC_P1 to U3. RECN to U3. RECP to U3.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | EAR_L | U3.32 (EAR_L) |
| 7 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 25 more in the pin evidence |
| 1 | MIC_N0 | U3.37 (MIC_N0) |
| 2 | MIC_P0 | U3.36 (MIC_P0) |
| 3 | MIC_P1 | U3.35 (MIC_P1) |
| 4 | RECN | U3.34 (RECN) |
| 5 | RECP | U3.33 (RECP) |

## JP2 · Supply contact

GND to U1. Net-(JP1-Pad2) to JP1.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 25 more in the pin evidence |
| 2 | Net-(JP1-Pad2) | JP1.2, SJ3.2 |

## JP6 · Modem GPIO

GPIO1/SCL and GPIO2/SDA reach U3 as alternate labels. Confirm mode, SYSRST and VDDIO.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 25 more in the pin evidence |
| 1 | GPIO1/SCL | U3.54 (GPIO1/SCL) |
| 2 | GPIO2/SDA | U3.53 (GPIO2/SDA) |
| 3 | VDDIO | C10.1, U2.1 (VCCA), U2.8 (OE), U3.41 (VDDIO) |
| 5 | ~{SYSRST} | U3.31 (~{SYSRST}) |

## JP7 · Serial access

RX2-2.8V to U3. TX2-2.8V to U3.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RX2-2.8V | U3.43 (RXD2) |
| 2 | TX2-2.8V | U3.44 (TXD2) |

## JP9 · USB data

R10 and R11 couple pins 4 and 3 to USB- and USB+. Verify ground and supply separately.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 25 more in the pin evidence |
| 3 | Net-(JP9-Pad3) | R11.1 |
| 4 | Net-(JP9-Pad4) | R10.1 |
| 2 | unconnected-(JP9-Pad2) | — |
| 5 | unconnected-(JP9-Pad5) | — |

## JP3 · Arduino host

RXI and TXO plus RX-SOFT, TX-SOFT, GRX-SOFT and GTX-SOFT require routing checks. RING and ON/OFF are separate.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | SJ5.1 |
| 5V | 5V | R2.2, SJ5.3 |
| GND@0 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 23 more in the pin evidence |
| GND@1 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 23 more in the pin evidence |
| GND@2 | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 23 more in the pin evidence |
| D9 | GRX-SOFT | SJ10.3 |
| D8 | GTX-SOFT | SJ9.3 |
| D7 | ON/OFF | SJ1.3 |
| RES | RESET | S2.3 (2) |
| A0 | RING | U3.4 (RING) |
| D3 | RX-SOFT | SJ6.3 |
| RX | RXI | SJ7.1, SJ9.1 |
| D2 | TX-SOFT | SJ7.3 |
| TX | TXO | SJ6.1, SJ10.1 |
| VIN | VRAW | C1.2, R1.1, U1.2 (VIN) |
| D5 | unconnected-(JP3-*D5-PadD5) | — |
| D6 | unconnected-(JP3-*D6-PadD6) | — |
| D10 | unconnected-(JP3-*D10-PadD10) | — |
| D11 | unconnected-(JP3-*D11-PadD11) | — |
| A1 | unconnected-(JP3-PadA1) | — |
| A2 | unconnected-(JP3-PadA2) | — |
| A3 | unconnected-(JP3-PadA3) | — |
| A4 | unconnected-(JP3-PadA4) | — |
| A5 | unconnected-(JP3-PadA5) | — |
| AREF | unconnected-(JP3-PadAREF) | — |
| D4 | unconnected-(JP3-PadD4) | — |
| D12 | unconnected-(JP3-PadD12) | — |
| D13 | unconnected-(JP3-PadD13) | — |
| IOREF | unconnected-(JP3-PadIOREF) | — |
| SCL | unconnected-(JP3-PadSCL) | — |
| SDA | unconnected-(JP3-PadSDA) | — |

## JP8 · High side serial

GND to U1. Net-(JP8-4) to SJ8. RX-HV to U2. TX-HV to U2.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| GND | GND | BAT1.GND (-), C1.1, C2.2, C3.2, C4.2, C5.2, C6.C (-), C7.2, C8.2, C9.2, C10.2, C11.2 and 25 more in the pin evidence |
| VCC | Net-(JP8-4) | SJ8.1 |
| TXO | RX-HV | SJ6.2, U2.11 (B3) |
| RXI | TX-HV | SJ7.2, U2.10 (B4) |
| DTR | unconnected-(JP8-1-PadDTR) | — |
| CTS | unconnected-(JP8-5-PadCTS) | — |
