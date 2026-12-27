# ZX Distance and Gesture Sensor PTH · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Resolve controller, optical receiver and drive stages.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes I2C_SCL, I2C_SDA, ICSPCLK/DATA_RDY · connects to U1 PIC16F1823-14PINTSSOP / R11 4.7K

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | I2C_SCL | R11.1, U1.10 (RC0) |
| 3 | I2C_SDA | R10.1, U1.9 (RC1) |
| 1 | ICSPCLK/DATA_RDY | TP4.P$1 (1), U1.12 (RA1/ICSPCLK) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes GND, UART_RX, UART_TX, VCC · connects to U1 PIC16F1823-14PINTSSOP

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C2.2, C3.2, C5.2, C7.2, C8.2, Q2.2 (S), R2.2, R12.1, TP2.P$1 (1), U1.14 (VSS), U2.2 (V-) and 5 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C5.2, C7.2, C8.2, Q2.2 (S), R2.2, R12.1, TP2.P$1 (1), U1.14 (VSS), U2.2 (V-) and 5 more in the pin evidence |
| 2 | UART_RX | U1.6 (RC4) |
| 3 | UART_TX | U1.5 (RC5) |
| 4 | VCC | C1.1, C3.1, C4.2, C5.1, C6.2, C7.1, C8.1, R5.2, R7.2, R9.2, SJ1.2, SJ2.2 and 7 more in the pin evidence |
| 1 | unconnected-(JP1-Pad1) | — |
