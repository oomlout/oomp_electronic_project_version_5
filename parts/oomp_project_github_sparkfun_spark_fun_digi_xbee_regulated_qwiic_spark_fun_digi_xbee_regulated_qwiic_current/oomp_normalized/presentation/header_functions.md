# Spark Fun Digi XBee Regulated Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Control and status

Use the control or status pins · Exposes EN · connects to R3 10k / U2 AP63203

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | R3.1, U2.2 (EN) |

## J3 · Supply input

Feed the input rail · Exposes VIN

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | C1.1, R3.2, U2.3 (VIN) |

## J5 · Digital I/O

Connect external digital inputs or outputs · Exposes D0, D1/SCL, D2/SPI_CLK, D3/SPI_~{CS}, D4/SPI_PICO, D5/ASSOCIATE, D6/~{RTS} and more · connects to J2 XBEE_UPDATEXBEE_SMD / S2 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | J2.20 (DIO0/AD0), S2.1, S2.2 |
| 2 | D1/SCL | J2.19 (SCL/DIO1/AD1), J4.4, R15.1 |
| 3 | D2/SPI_CLK | J2.18 (ATTN/CLK/~{RTS2}/DIO2/AD2) |
| 4 | D3/SPI_~{CS} | J2.17 (~{CS}/~{CTS2}/DIO3/AD3) |
| 10 | D4/SPI_PICO | J2.11 (PICO/TX2/DIO4) |
| 6 | D5/ASSOCIATE | J2.15 (ASSOCIATE/DIO5), R12.1 |
| 5 | D6/~{RTS} | J2.16 (~{RTS}/DIO6) |
| 9 | D7/~{CTS} | J2.12 (~{CTS}/DIO7) |
| 8 | D9/~{SLEEP} | J2.13 (~{SLEEP}/DIO9) |
| 7 | unconnected-(J5-Pad7) | — |

## J6 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, D8/~{DTR}, D10/RSSI_PWM, D11/SDA, D12/SPI_POCI, D13/TXO, D14/RXI and more · connects to J2 XBEE_UPDATEXBEE_SMD / S1 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, C5.1, C7.1, C8.1, C9.1, C10.1, I2C_PU0.2, J2.1 (VCC), J4.2, L1.P$2 (2), R11.1 and 1 more in the pin evidence |
| 9 | D8/~{DTR} | J2.9 (DTR/DIO8) |
| 6 | D10/RSSI_PWM | J2.6 (VUSB/RSSI/DIO10), R2.1 |
| 7 | D11/SDA | J2.7 (D+/SDA/DIO11), J4.3, R14.1 |
| 4 | D12/SPI_POCI | J2.4 (POCI/DIO12) |
| 2 | D13/TXO | J2.2 (DOUT) |
| 3 | D14/RXI | J2.3 (DIN/~{CONFIG}) |
| 10 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J2.10 (GND), J4.1 and 7 more in the pin evidence |
| 8 | unconnected-(J6-Pad8) | — |
| 5 | ~{RESET} | C6.1, J2.5 (~{RESET}), S1.1, S1.2 |
