# Adafruit TPS65131 Split Power Supply · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check L1 and L2 YSMC0420V-4R7M against the NR401 land pattern before reuse.

## JP2 · Power and control

Connect supply rails and control signals · Exposes +12V, -12V, ENABLE, GND, VDD · connects to U1 TPS65131 / R5 47K

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +12V | C4.2, C9.1, C40.2, D1.C, R1.2, U1.23 (VPOS) |
| 7 | -12V | C5.2, C50.2, D2.A, R3.1, R6.1, U1.15 (VNEG) |
| 5 | ENABLE | R5.1, U1.10 (ENN), U1.8 (ENP) |
| 2 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C40.1, C50.1, L2.P$2 (2), U1.11 (PSN) and 6 more in the pin evidence |
| 4 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C40.1, C50.1, L2.P$2 (2), U1.11 (PSN) and 6 more in the pin evidence |
| 6 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C40.1, C50.1, L2.P$2 (2), U1.11 (PSN) and 6 more in the pin evidence |
| 3 | VDD | C2.2, Q1.2 (S), R5.2, R7.1, U1.5 (INN), U1.6 (INN) |
