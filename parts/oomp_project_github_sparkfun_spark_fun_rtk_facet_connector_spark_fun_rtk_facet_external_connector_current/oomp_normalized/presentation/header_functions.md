# Spark Fun RTK Facet External Connector · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J11 · GNSS serial port 2

ZED-RXI2 and ZED-TXO2 carry receiver port 2 data alongside GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | D6.2, J1.1, J1.2, J1.3, J2.4, J4.1, J5.GND, J5.GND2 (GND), J5.SHLD1 (SHLD), J5.SHLD2 (SHLD), J5.SHLD3 (SHLD), J5.SHLD4 (SHLD) and 6 more in the pin evidence |
| 4 | Net-(F1-Pad1) | F1.1, J9.1 |
| 2 | ZED-RXI2 | J6.4, J9.3 |
| 3 | ZED-TXO2 | J6.3, J9.2 |

## J12 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, EXTERNAL_SERIAL1_RXI, EXTERNAL_SERIAL1_TXO, GND · connects to J2 CONN_04JST-SMD-LOCKING / J6 FPC_12_0.5MM_BACKFLIP

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | J2.1, J4.2, J6.7, J6.8 |
| 2 | EXTERNAL_SERIAL1_RXI | J2.3, J6.12 |
| 3 | EXTERNAL_SERIAL1_TXO | J2.2, J6.11 |
| 1 | GND | D6.2, J1.1, J1.2, J1.3, J2.4, J4.1, J5.GND, J5.GND2 (GND), J5.SHLD1 (SHLD), J5.SHLD2 (SHLD), J5.SHLD3 (SHLD), J5.SHLD4 (SHLD) and 6 more in the pin evidence |
