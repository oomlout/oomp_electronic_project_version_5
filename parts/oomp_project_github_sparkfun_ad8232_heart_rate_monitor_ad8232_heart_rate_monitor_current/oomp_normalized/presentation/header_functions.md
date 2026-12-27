# AD8232 Heart Rate Monitor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · AD8232 electrode contacts

LA and RA reach U1 +IN and -IN through R3 and R4. RL reaches RLD through R5. JP2 parallels all three contacts.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | LA | JP2.RING (RIGHT), R1.1, R3.1 |
| 3 | RA | JP2.SLEEVE, R2.1, R4.1 |
| 1 | RL | JP2.TIP (LEFT), R5.2 |

## JP3 · AD8232 output and lead status

SIGNAL_OUT taps U1 OUT and the optional LED branch. LO+, LO- and SDN connect to U1, with 3.3V and GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, R10.1, R15.2, R17.1, R20.2, U1.15 (FR), U1.17 (+VS) |
| 1 | GND | C5.2, C7.2, R14.1, R19.1, SJ4.1, U1.16 (GND), U1.PAD (GND_PAD) |
| 5 | LO+ | U1.12 (LO+) |
| 4 | LO- | U1.11 (LO-) |
| 6 | SDN | R15.1, U1.13 (~{SDN}) |
| 3 | SIGNAL_OUT | C1.1, R9.1, R16.2, U1.10 (OUT) |
