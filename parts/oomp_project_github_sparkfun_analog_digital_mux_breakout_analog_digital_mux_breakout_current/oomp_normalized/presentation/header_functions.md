# Analog Digital Mux Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Multiplexer common and select

SIG is the common signal. S0 through S3 select a channel and EN controls the switch.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | EN | R1.2, U1.15 (EN) |
| 1 | GND | C1.2, R1.1, U1.12 (GND) |
| 4 | S0 | U1.10 (S0) |
| 5 | S1 | U1.11 (S1) |
| 6 | S2 | U1.14 (S2) |
| 7 | S3 | U1.13 (S3) |
| 8 | SIG | U1.1 (COM) |
| 2 | VCC | C1.1, U1.24 (VCC) |

## JP1 · Multiplexer channels

C0 through C15 provide the sixteen selectable signal connections.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | C0 | U1.9 (CHAN0) |
| 2 | C1 | U1.8 (CHAN1) |
| 3 | C2 | U1.7 (CHAN2) |
| 4 | C3 | U1.6 (CHAN3) |
| 5 | C4 | U1.5 (CHAN4) |
| 6 | C5 | U1.4 (CHAN5) |
| 7 | C6 | U1.3 (CHAN6) |
| 8 | C7 | U1.2 (CHAN7) |
| 9 | C8 | U1.23 (CHAN8) |
| 10 | C9 | U1.22 (CHAN9) |
| 11 | C10 | U1.21 (CHAN10) |
| 12 | C11 | U1.20 (CHAN11) |
| 13 | C12 | U1.19 (CHAN12) |
| 14 | C13 | U1.18 (CHAN13) |
| 15 | C14 | U1.17 (CHAN14) |
| 16 | C15 | U1.16 (CHAN15) |
