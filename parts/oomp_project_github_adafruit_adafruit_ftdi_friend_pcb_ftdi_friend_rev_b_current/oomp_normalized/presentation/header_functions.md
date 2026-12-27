# FTDI Friend Rev B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## FTDI0 · UART serial

Connect serial transmit and receive lines · Exposes CTS, GND, RX, TX, VCCOUT · connects to IC1 FT232RL / R5 22

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | IC1.11 (~{CTS}) |
| 1 | GND | C1.2, C2.2, C3.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND, CN1.SPRT@1 (GND), CN1.SPRT@2 (GND), CN1.SPRT@3 (GND), CN1.SPRT@4 (GND), IC1.10 (~{DCD}), IC1.18 (GND) and 6 more in the pin evidence |
| 6 | Net-(FTDI0-Pad6) | R1.1 |
| 5 | RX | IC1.5 (RXD) |
| 4 | TX | R5.1 |
| 3 | VCCOUT | SJ1.2, SJ4.1 |
