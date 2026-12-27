# Adafruit Bluefruit LE UART Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes CTS_5V, DFU_5V, GND, MODE_5V, RTS_O, RXD_5V, TX_O and more · connects to U1 NRF51822_MODULE_MDBT40 / D4 1n4148

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CTS_5V | D4.C |
| 1 | DFU_5V | D7.C |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, D1.C, D2.C, SW1.S2, U1.1 (GND), U1.13 (GND), U1.16 (P0.30), U1.2 (GND), U1.25 (GND) and 3 more in the pin evidence |
| 8 | MODE_5V | D6.C, R7.1 |
| 3 | RTS_O | U1.26 (P0.08) |
| 5 | RXD_5V | D5.C |
| 6 | TX_O | U1.27 (P0.09) |
| 4 | VIN | D8.A |
