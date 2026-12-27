# SparkFun Ethernet Adapter for Teensy · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Ethernet pairs and LED

Access the RD and TD differential pairs, LED signal and ground on the Ethernet adapter.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C2.2, C4.2, J2.11, J2.9, J2.SH |
| 2 | LED | J2.12 |
| 1 | RD+ | U1.6 (RD+) |
| 6 | RD- | U1.8 (RD-) |
| 4 | TD+ | U1.1 (TD+) |
| 3 | TD- | U1.3 (TD-) |
