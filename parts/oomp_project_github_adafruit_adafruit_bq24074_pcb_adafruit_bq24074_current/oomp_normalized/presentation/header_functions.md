# Adafruit BQ24074 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Ground access

Connect the common return · Exposes GND

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, JP3.1, JP3.10, JP3.3, R1.2 and 18 more in the pin evidence |

## JP4 · Supply input

Feed the input rail · Exposes VBUS

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBUS | C1.1, C9.1, D2.C, D4.C, JP3.11, X4.13 (IN) |

## JP3 · Power and control

Connect supply rails and control signals · Exposes GND, ISET, OUT, THERM, VBUS, VLIPO, ~{CE} and more · connects to X4 BQ24074 / R3 590

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, JP2.1, R1.2, R2.2, R4.1 and 16 more in the pin evidence |
| 10 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, JP2.1, R1.2, R2.2, R4.1 and 16 more in the pin evidence |
| 3 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, JP2.1, R1.2, R2.2, R4.1 and 16 more in the pin evidence |
| 8 | ISET | R3.1, R5.1, R9.1, X4.16 (ISET) |
| 4 | OUT | C2.1, C3.1, C4.1, D1.A, D3.A, SJ1.1, SJ2.1, SYSOUT0.1 (2), X4.10 (OUT), X4.11 (OUT) |
| 9 | THERM | THERM0.2, X4.1 (TS) |
| 11 | VBUS | C1.1, C9.1, D2.C, D4.C, JP4.1, X4.13 (IN) |
| 2 | VLIPO | BATT0.1 (2), C5.1, C6.1, X4.2 (BAT), X4.3 (BAT) |
| 7 | ~{CE} | R8.1, X4.4 (~{CE}) |
| 5 | ~{CHG} | R7.1, X4.9 (~{CHG}) |
| 6 | ~{PGOOD} | R11.1, X4.7 (~{PGOOD}) |

## JP1 · USB data

Access the USB data pair · Exposes D+, D- · connects to X2 USB Type C

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D+ | X2.A6 (D+), X2.B6 (D+) |
| 2 | D- | X2.A7 (D-), X2.B7 (D-) |
