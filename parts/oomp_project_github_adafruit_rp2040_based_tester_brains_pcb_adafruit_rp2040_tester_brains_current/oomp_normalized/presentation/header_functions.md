# Adafruit RP2040 Tester Brains · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP8 · I2C, UART and SWD

Use the serial pairs or SWCLK, SWDIO and target reset. GPIO28, VMEAS and the supply contacts share this header.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 3.3V | C2.1, C3.1, C5.1, C6.1, C7.1, CB1.S71 (3.3V), CB1.S72 (3.3V), CONN1.2 (V+), IC1.8 (VDD), JP1.29, JP1.30, R5.1 and 6 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND) and 54 more in the pin evidence |
| 9 | GPIO28 | CB1.S67 (GPIO28/AD2), CB1.S68 (GPIO28/AD2), X3.7 (#28) |
| 10 | RXI | SW2.O2, SW2.S1, X3.11 (RXD) |
| 2 | SCL | CB1.S13 (GPIO5), CB1.S14 (GPIO5), CONN1.4 (SCL), X3.13 (SCL) |
| 1 | SDA | CB1.S11 (GPIO4), CB1.S12 (GPIO4), CONN1.3 (SDA), X3.14 (SDA) |
| 8 | SWCLK | CB1.S10 (GPIO3), CB1.S9 (GPIO3), X3.10 (SWCLK) |
| 7 | SWDIO | CB1.S7 (GPIO2), CB1.S8 (GPIO2), X3.9 (SWDIO) |
| 6 | TARGET_RESET | CB1.S63 (GPIO27/AD1), CB1.S64 (GPIO27/AD1), X3.8 (RESET) |
| 11 | TXO | SW2.O1, SW2.S2, X3.12 (TXD) |
| 3 | VBAT | C1.1, Q2.3 (D), X3.1 (VBAT) |
| 4 | VMEAS | R1.2, X3.15 (VMEAS) |
