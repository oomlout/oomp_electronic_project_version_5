# Bluetooth Mate · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · UART serial

Connect serial transmit and receive lines · Exposes CTS_5V, GND, RTS_5V, RX_5V, TX_5V, VCC · connects to Q2 MOSFET-NCHANNELSMD / R8 10K

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CTS_5V | R2.2 |
| 6 | GND | C1.C (-), C3.C (-), C4.2, R1.2, R6.2, R9.1, U1.1 (GND), U1.12 (GND1), U1.28 (GND2), U1.29 (GND3), U3.2 (GND) |
| 1 | RTS_5V | Q2.3 (D), R8.2 |
| 2 | RX_5V | R5.2 |
| 3 | TX_5V | Q1.3 (D), R4.2 |
| 4 | VCC | C1.A (+), R4.1, R8.1, U3.1 (IN), U3.3 (EN) |

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes PIO4 · connects to U1 BLUETOOTH-RN41

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PIO4 | R9.2, U1.22 (PIO4) |
