# FTDI Friend Rev A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## FTDI0 · UART serial

Connect serial transmit and receive lines · Exposes CTS, GND, RX, TX, VCCOUT · connects to IC1 FT232RL / R5 10

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | IC1.11 (~{CTS}) |
| 1 | GND | C1.-, C2.2, C3.2, CN1.GND, IC1.18 (GND), IC1.21 (GND), IC1.25 (GND), IC1.26 (TEST), IC1.7 (GND) |
| 6 | Net-(FTDI0-Pad6) | R1.1 |
| 5 | RX | IC1.5 (RXD) |
| 4 | TX | R5.1 |
| 3 | VCCOUT | SJ1.2, SJ4.1 |
