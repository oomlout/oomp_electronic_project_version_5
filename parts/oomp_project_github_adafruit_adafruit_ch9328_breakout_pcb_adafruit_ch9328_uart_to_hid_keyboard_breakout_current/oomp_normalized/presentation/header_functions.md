# Adafruit CH9328 UART to HID Keyboard Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Control and status

Use the control or status pins · Exposes GND, RX, VCC, ~{RST} · connects to IC2 CH9328_SKINNY / X1 JST SH 3P

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, IC2.8 (GND), LED2.C, R1.1, R5.1, R5.2 (1), R5.3 (1), R5.4 (1) and 6 more in the pin evidence |
| 3 | RX | IC2.3 (RXD), X1.1 |
| 1 | VCC | C4.1, SJ1.2, X1.2 |
| 4 | ~{RST} | C3.1, IC2.1 (~{RESET}) |
