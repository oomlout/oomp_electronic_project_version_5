# Spectacle Accelerometer Input Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** unexpected copper U1.31 · unexpected copper U1.32 · unexpected copper U1.1 · unexpected copper U1.14 · unexpected copper U1.15 · unexpected copper U1.16 · unexpected copper U1.2 · unexpected copper U1.3 · unexpected copper U1.4 · unexpected copper U1.6 · unexpected copper U1.7 · unexpected copper U1.9 · unexpected copper U1.10 · unmapped nets ['N$1', 'N$10', 'N$12', 'N$14', 'N$15', 'N$16', 'N$17', 'N$18', 'N$19', 'N$20', 'N$7', 'N$8', 'N$9'] · U4/U5 switched by I2C_OUT_EN. Separate internal sensor bus. 13 U1 singleton copper nets disagree with NC, including three routed stubs.

## J5 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO · connects to U1 CY8C4146LQI-S422

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.C (-), C8.2, C9.2, C10.2, D2.C, D3.C and 17 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.C (-), C8.2, C9.2, C10.2, D2.C, D3.C and 17 more in the pin evidence |
| 4 | RXI | U1.21 (P0.4) |
| 5 | TXO | U1.22 (P0.5) |
| 3 | unconnected-(J5-Pad3) | — |
| 6 | unconnected-(J5-Pad6) | — |

## J1 · SWD programming

SWD_CLK and SWD_DATA provide debug access alongside XRES, 3.3V and GND.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C7.A (+), C8.1, JP1.2, R1.2, R2.1, R5.2, R7.2, R8.2, R9.2, U1.27 (VDD) and 3 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.C (-), C8.2, C9.2, C10.2, D2.C, D3.C and 18 more in the pin evidence |
| 4 | SWD_CLK | U1.12 (P3.3) |
| 5 | SWD_DATA | U1.11 (P3.2) |
| 3 | XRES | R1.1, SW1.1, U1.24 (XRES) |
