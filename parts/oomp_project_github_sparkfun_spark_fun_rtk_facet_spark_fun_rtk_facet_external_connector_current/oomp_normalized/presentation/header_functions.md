# Spark Fun RTK Facet External Connector · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J11 · GNSS serial port 2

ZED-RXI2 and ZED-TXO2 carry receiver port 2 data alongside GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | D1.2 (GND), J1.1 (Pin_1), J1.2 (Pin_2), J1.3 (Pin_3), J2.4 (Pin_4), J3.1 (Pin_1), J3.2 (Pin_2), J4.1 (Pin_1), J5.GND, J5.S (SHIELD), J9.4 (Pin_4), J12.1 (Pin_1) and 2 more in the pin evidence |
| 4 | Net-(J11-Pin_4) | F1.2, J9.1 (Pin_1) |
| 2 | ZED-RXI2 | J3.4 (Pin_4), J9.3 (Pin_3) |
| 3 | ZED-TXO2 | J3.3 (Pin_3), J9.2 (Pin_2) |

## J12 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, EXTERNAL_SERIAL1_RXI, EXTERNAL_SERIAL1_TXO, GND · connects to J2 JST_Locking_4 / J3 Conn_01x12_FPC_0.5mm

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | J2.1 (Pin_1), J3.7 (Pin_7), J3.8 (Pin_8), J4.2 (Pin_2) |
| 2 | EXTERNAL_SERIAL1_RXI | J2.3 (Pin_3), J3.12 (Pin_12) |
| 3 | EXTERNAL_SERIAL1_TXO | J2.2 (Pin_2), J3.11 (Pin_11) |
| 1 | GND | D1.2 (GND), J1.1 (Pin_1), J1.2 (Pin_2), J1.3 (Pin_3), J2.4 (Pin_4), J3.1 (Pin_1), J3.2 (Pin_2), J4.1 (Pin_1), J5.GND, J5.S (SHIELD), J9.4 (Pin_4), J11.1 (Pin_1) and 2 more in the pin evidence |
