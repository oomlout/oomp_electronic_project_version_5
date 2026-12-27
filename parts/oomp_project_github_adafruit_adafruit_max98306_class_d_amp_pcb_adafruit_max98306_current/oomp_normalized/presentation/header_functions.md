# Adafruit MAX98306 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Gain straps

Even pads reach GAIN1. Pins 1 and 5 use 100k to VDD and GND. Pins 3 and 7 are direct. Shunts unknown.

[Highlight B2](functional_blocks.html#B2) · Physical role `configuration/mode`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GAIN1 | JP3.1, R1.2, U1.P$5 (GAIN) |
| 4 | GAIN1 | JP3.1, R1.2, U1.P$5 (GAIN) |
| 6 | GAIN1 | JP3.1, R1.2, U1.P$5 (GAIN) |
| 8 | GAIN1 | JP3.1, R1.2, U1.P$5 (GAIN) |
| 7 | GND | C1.2 (P$2), C6.2 (P$2), JP3.8, R4.1, U1.P$1 (PGND), U1.P$8 (PGND), U1.P$THERMAL (THERMAL) |
| 1 | Net-(JP1-Pad1) | R3.1 |
| 5 | Net-(JP1-Pad5) | R4.2 |
| 3 | VDD | C1.1 (P$1), C6.1 (P$1), JP3.9, R3.2, R5.2, U1.P$11 (PVDD), U1.P$12 (PVDD) |

## JP3 · Stereo inputs and gain

IN_LEFT± and IN_RIGHT± couple via C2–5. GAIN2 reaches GAIN1 via R1. SHUTDOWN pulls to VDD.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GAIN1 | JP1.2, JP1.4, JP1.6, JP1.8, R1.2, U1.P$5 (GAIN) |
| 2 | GAIN2 | R1.1 |
| 8 | GND | C1.2 (P$2), C6.2 (P$2), JP1.7, R4.1, U1.P$1 (PGND), U1.P$8 (PGND), U1.P$THERMAL (THERMAL) |
| 6 | IN_LEFT+ | C2.1 (P$1) |
| 5 | IN_LEFT- | C3.1 (P$1) |
| 3 | IN_RIGHT+ | C4.1 (P$1) |
| 4 | IN_RIGHT- | C5.1 (P$1) |
| 7 | SHUTDOWN | R5.1, U1.P$2 (SHDN) |
| 9 | VDD | C1.1 (P$1), C6.1 (P$1), JP1.3, R3.2, R5.2, U1.P$11 (PVDD), U1.P$12 (PVDD) |
