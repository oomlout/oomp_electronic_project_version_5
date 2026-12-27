# pt1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · UART serial

Connect serial transmit and receive lines · Exposes /RX_IN, /TX_OUT, GND, USB3_N, USB3_P, VUSB_SW_OUT · connects to IC1 CH343P / IC2 SL2.1A

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | /RX_IN | IC1.5 (RXD) |
| 3 | /TX_OUT | IC1.4 (TXD) |
| 6 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C12.1 and 38 more in the pin evidence |
| 4 | USB3_N | D2.1 (I/O_1), IC2.3 (DM3) |
| 5 | USB3_P | D2.3 (I/O_2), IC2.4 (DP3) |
| 1 | VUSB_SW_OUT | C7.2, C8.2, C9.2, CON3.VBUS (V), IC4.1 (VOUT), R4.2, SJ1.1 |
