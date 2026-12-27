# FTDI Smart Basic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control and status

Use the control or status pins · Exposes SELECT, ~{OE} · connects to U3 TS3USB221A / R3 1K

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SELECT | D4.A, R3.2, U3.9 (S) |
| 1 | ~{OE} | R4.1, U3.6 (~{OE}) |
