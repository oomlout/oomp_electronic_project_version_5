# SparkFun Serial MP3 Player Shield - MY1690X-16S · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## B1 · Arduino audio controls

SCL, SDA and reset share the rows with jumper options, 3.3 V, 5 V and ground.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | J3.2 (Pin_2) |
| 5V | 5V | D2.2 (A) |
| GND | GND | C1.2, C2.2, C3.2, C7.2, C8.2, D1.1 (K), D4.1 (K), D5.2 (GND), J1.R2, J2.1 (Pin_1), J3.1 (Pin_1), J4.GND and 9 more in the pin evidence |
| D5 | Net-(B1-*D5) | JP3.1 (A) |
| D9 | Net-(B1-*D9) | JP6.1 (A) |
| ~{RESET} | Net-(B1-Pad~{RESET}) | SW1.2 |
| D4 | Net-(JP4-A) | JP4.1 (A) |
| D8 | Net-(JP5-A) | JP5.1 (A) |
| A5/SCL | SCL | J3.4 (Pin_4) |
| A4/SDA | SDA | J3.3 (Pin_3) |
| D3 | unconnected-(B1-*D3-PadD3) | — |
| D6 | unconnected-(B1-*D6-PadD6) | — |
| D10 | unconnected-(B1-*D10-PadD10) | — |
| D11 | unconnected-(B1-*D11/PICO-PadD11) | — |
| D12 | unconnected-(B1-D12/POCI-PadD12) | — |
| D13 | unconnected-(B1-D13/SCK-PadD13) | — |
| A0 | unconnected-(B1-PadA0) | — |
| A1 | unconnected-(B1-PadA1) | — |
| A2 | unconnected-(B1-PadA2) | — |
| A3 | unconnected-(B1-PadA3) | — |
| AREF | unconnected-(B1-PadAREF) | — |
| D0/TXO | unconnected-(B1-PadD0/TXO) | — |
| D1/RXI | unconnected-(B1-PadD1/RXI) | — |
| D2 | unconnected-(B1-PadD2) | — |
| D7 | unconnected-(B1-PadD7) | — |
| IOREF | unconnected-(B1-PadIOREF) | — |
| NC | unconnected-(B1-PadNC) | — |
| VIN | unconnected-(B1-PadVIN) | — |

## J2 · Stereo line contacts

DAC_L and DAC_R reach pins 2 and 3 via C5 and C4 with VCC and return.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND, C1.2, C2.2, C3.2, C7.2, C8.2, D1.1 (K), D4.1 (K), D5.2 (GND), J1.R2, J3.1 (Pin_1), J4.GND and 9 more in the pin evidence |
| 2 | Net-(J2-Pin_2) | C5.2, J1.T |
| 3 | Net-(J2-Pin_3) | C4.2, J1.R1 |
| 4 | VCC | L1.1, R4.2, R7.2, U2.4 (VCC) |

## J5 · Open ISP footprint

The ISP label has no assigned electrical nets here.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | unconnected-(J5-GND-Pad6) | — |
| 1 | unconnected-(J5-MISO-Pad1) | — |
| 4 | unconnected-(J5-MOSI-Pad4) | — |
| 3 | unconnected-(J5-SCK-Pad3) | — |
| 2 | unconnected-(J5-VCC-Pad2) | — |
| 5 | unconnected-(J5-~{RESET}-Pad5) | — |
