# Lumi Drive · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Power rails

Exposes 5V, GND

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | D3.A |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C10.2, C12.2, C14.2, C15.1, C16.1 and 21 more in the pin evidence |

## J5 · Analog and digital I/O

A3, A4, D8 and D9 expose the SAMD pins alongside 3.3V and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C4.1, C9.1, C10.1, C12.1, C14.1, FB1.1, R5.2, R10.2, TP4.P$1 (1), U2.17 (VDDIO), U2.36 (VDDIO), U2.44 (VDDIN) and 4 more in the pin evidence |
| 1 | A3 | U2.9 (A3_PA04(AIN4/REFB/SER0:0/TC0:0)) |
| 2 | A4 | U2.10 (A4_PA05(AIN5/SER0:1/TC0:1)) |
| 3 | D8 | U2.11 (D8_PA06(AIN6/SER0:2/TC1:0)) |
| 4 | D9 | U2.12 (D9_PA07(AIN7/SER0:3/TC1:1)) |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C8.2, C9.2, C10.2, C12.2, C14.2, C15.1, C16.1 and 21 more in the pin evidence |
