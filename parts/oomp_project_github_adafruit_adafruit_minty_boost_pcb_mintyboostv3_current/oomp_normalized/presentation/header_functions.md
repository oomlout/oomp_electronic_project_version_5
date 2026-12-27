# mintyboostv3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## +0 · Battery access

Access the battery connections · Exposes BATT+

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BATT+ | C1.1, C3.+, IC1.6 (VIN), L1.1 |

## -0 · Ground access

Connect the common return · Exposes GND

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.-, C4.-, IC1.1 (GND), IC1.3 (SHDN), IC1.8 (PGND), R1.1, R3.1, R5.1, X1.4 |
