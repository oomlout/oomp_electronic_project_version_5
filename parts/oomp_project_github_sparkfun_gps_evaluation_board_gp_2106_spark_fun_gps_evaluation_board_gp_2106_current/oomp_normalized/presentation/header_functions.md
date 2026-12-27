# Spark Fun GPS Evaluation Board GP 2106 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · GPS on/off control

ONOFF reaches the control circuit at Q3.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ONOFF | Q3.3 (D), R6.1, S1.1 |

## JP7 · Clock output

Access the timing signal · Exposes 1PPS · connects to Q4 MOSFET-NCHANNELSMD / R8 10k

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1PPS | Q4.3 (D), R8.1 |
