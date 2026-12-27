# Adafruit CAN Pal Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · CAN bus and logic

CAN_H and CAN_L reach the bus side of IC1. CAN1_RX, CAN1_TX and CAN1_S reach its logic side.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CAN1_RX | IC1.4 (RXD) |
| 3 | CAN1_S | IC1.8 (S) |
| 4 | CAN1_TX | IC1.1 (TXD) |
| 2 | CAN_H | IC1.7 (CANH), SW2.O1, X4.3 |
| 1 | CAN_L | IC1.6 (CANL), SW2.O2, X4.1 |
| 6 | GND | C1.2, C16.2, C17.2, IC1.2 (GND), IC3.2 (GND), X4.2 |
| 7 | VCC | C17.1, IC1.5 (VIO), IC3.3 (~{SHDN}), IC3.5 (VIN) |
