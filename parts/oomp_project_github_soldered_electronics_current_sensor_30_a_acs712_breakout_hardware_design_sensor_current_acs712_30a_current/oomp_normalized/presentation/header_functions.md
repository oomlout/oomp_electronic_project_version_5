# ACS712 30A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · Current signal and reference

OUT taps U2 and selectable feedback through K3. VREF comes from U3 and biases U2. GND and VCC complete the header.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, R3.1, U1.5 (GND), U2.2 (V-), U3.2 (V-) |
| 2 | OUT | K3.1, K3.3, K3.5, U2.1 (OUT) |
| 4 | VCC | C2.2, C5.2, C6.2, R1.2, U1.8 (VCC), U2.5 (V+), U3.5 (V+) |
| 3 | VREF | U2.3 (IN+), U3.1 (OUT), U3.4 (IN-) |
