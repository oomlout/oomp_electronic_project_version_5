# Spark Fun Tensor Flow Ambiq Apollo3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Serial target

UART-RX and UART-TX reach U5 alongside DTR. Check FTDI_VCC through D2.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | FTDI_VCC | D2.A |
| 6 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J1.1, J1.2 and 41 more in the pin evidence |
| 3 | UART-RX | TP6.P$1 (1), U5.RXI-0 (~{D49(RX0/SDA5/MISO5})) |
| 2 | UART-TX | TP5.P$1 (1), U5.TXO-0 (~{D48(TX0/SCL5/SCK5})) |
| 5 | unconnected-(J2-CTS-Pad5) | — |
| 1 | !DTR | C6.1, C7.1, R1.2 |

## J1 · Return row

Five ground contacts provide returns for external signals on J3.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J2.6 (GND), J4.1 and 37 more in the pin evidence |
| 2 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J2.6 (GND), J4.1 and 37 more in the pin evidence |
| 3 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J2.6 (GND), J4.1 and 37 more in the pin evidence |
| 4 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J2.6 (GND), J4.1 and 37 more in the pin evidence |
| 5 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J2.6 (GND), J4.1 and 37 more in the pin evidence |

## J3 · Artemis access

A16, A31, 44 and 45 reach U5 alongside VDD. Check returns at J1.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A16 | U5.AD16 (AD16(TRIG0/SCCRST)) |
| 1 | VDD | C2.2, C4.1, C11.1, D1.C, D2.C, J4.2, J5.1 (VCC), U5.VDD@36 (VDD*2), U5.VDD@37 (VDD*2), C1.1, C18.1, C20.1 and 19 more in the pin evidence |
| 5 | ~44 | U5.~D44 ((MOSI4)~{D44}) |
| 4 | ~45 | U5.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |
| 3 | ~A31 | U5.~AD31 (~{AD31(SCCCLK})) |

## J5 · SWD debug

SWDCK, SWDIO, AD33/SWO and reset reach U5 with VDD and ground.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | AMBIQ_!RST | U5.~RST (~{RST}), C6.2, C17.1, R27.1, S3.3 (2), S3.4 (2) |
| 3 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J1.1, J1.2 and 39 more in the pin evidence |
| 5 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J1.1, J1.2 and 39 more in the pin evidence |
| 9 | GND | BT1.2 (-), C2.1, C4.2, C9.1, C10.1, C11.2, D3.C, D4.C, D5.C, D6.C, J1.1, J1.2 and 39 more in the pin evidence |
| 4 | SWDCK | TP1.P$1 (1), U5.SWDCK (D20(SWDCK/TX1)) |
| 2 | SWDIO | TP2.P$1 (1), U5.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 1 | VDD | C2.2, C4.1, C11.1, D1.C, D2.C, J3.1, J4.2, U5.VDD@36 (VDD*2), U5.VDD@37 (VDD*2), C1.1, C18.1, C20.1 and 19 more in the pin evidence |
| 6 | ~AD33/SWO | U5.~AD33/SWO (~{AD33(SWO/32KHZ})) |
