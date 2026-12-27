# A111 Pulsed Radar Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Radar host

MISO, MOSI, SCLK, CS, ENABLE and INTERRUPT cross U4. Check BYP0 before supplying VIN and VCCIO.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/breakout`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ENABLE_RPI | J4.13 (GP27), U4.11 (B8) |
| 8 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J4.14 (GND), J4.20 (GND) and 41 more in the pin evidence |
| 5 | INTERRUPT_RPI | J4.22 (GP25), U4.12 (B7) |
| 3 | MISO_RPI | J4.21 (MISO), U4.18 (B3) |
| 4 | MOSI_RPI | J4.19 (MOSI), U4.13 (B6) |
| 2 | SCLK_RPI | J4.23 (SCLK), U4.19 (B2) |
| 7 | VCCIO | BYP0.1, J4.1 (3.3V), J4.17 (3.3V), U4.16 (VCCB) |
| 9 | VIN | BYP0.2, C9.1, J4.2 (5V), J4.4 (5V), U2.1 (IN), U2.3 (EN) |
| 1 | ~{CS}_RPI | J4.24 (CE0), U4.20 (B1) |

## J4 · Radar host

MISO, MOSI, SCLK, CS, ENABLE and INTERRUPT cross U4. Check BYP0 before supplying VIN and VCCIO.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | ENABLE_RPI | J1.6, U4.11 (B8) |
| 14 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.8, R1.1 and 37 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.8, R1.1 and 37 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.8, R1.1 and 37 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.8, R1.1 and 37 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.8, R1.1 and 37 more in the pin evidence |
| 22 | INTERRUPT_RPI | J1.5, U4.12 (B7) |
| 21 | MISO_RPI | J1.3, U4.18 (B3) |
| 19 | MOSI_RPI | J1.4, U4.13 (B6) |
| 23 | SCLK_RPI | J1.2, U4.19 (B2) |
| 1 | VCCIO | BYP0.1, J1.7, U4.16 (VCCB) |
| 17 | VCCIO | BYP0.1, J1.7, U4.16 (VCCB) |
| 2 | VIN | BYP0.2, C9.1, J1.9, U2.1 (IN), U2.3 (EN) |
| 4 | VIN | BYP0.2, C9.1, J1.9, U2.1 (IN), U2.3 (EN) |
| 26 | unconnected-(J4-CE1-Pad26) | — |
| 7 | unconnected-(J4-GP4-Pad7) | — |
| 11 | unconnected-(J4-GP17-Pad11) | — |
| 12 | unconnected-(J4-GP18#-Pad12) | — |
| 15 | unconnected-(J4-GP22-Pad15) | — |
| 16 | unconnected-(J4-GP23-Pad16) | — |
| 18 | unconnected-(J4-GP24-Pad18) | — |
| 10 | unconnected-(J4-RXI-Pad10) | — |
| 5 | unconnected-(J4-SCL-Pad5) | — |
| 3 | unconnected-(J4-SDA-Pad3) | — |
| 8 | unconnected-(J4-TXO-Pad8) | — |
| 24 | ~{CS}_RPI | J1.1, U4.20 (B1) |
