# TSH82 Configurable Op Amp Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Dual amplifier

Both input pairs reach selectable networks. OUT1 and OUT2 return beside VCC, VNEG and VREF.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +IN1 | C7.1, JP6.2 |
| 7 | +IN2 | C9.1, JP8.2 |
| 5 | -IN1 | C6.1, JP5.2 |
| 8 | -IN2 | C8.1, JP7.2 |
| 6 | OUT1 | C4.2, R7.2, U1.1 (OUT) |
| 9 | OUT2 | C5.2, R9.1, U1.7 (OUT) |
| 1 | VCC | C3.+, C10.1, R1.2, U1.8 (P$V+) |
| 2 | VNEG | C1.-, C2.2, C3.-, C10.2, R2.1, U1.4 (P$V-) |
| 3 | VREF | C1.+, C2.1, JP1.1, JP2.3, JP3.1, JP4.3, JP9.2, JP10.2, R1.1, R2.2 |
