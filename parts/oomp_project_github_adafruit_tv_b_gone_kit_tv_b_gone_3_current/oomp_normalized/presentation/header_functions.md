# TV-B-Gone 3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing pad -0.1 · split or absent net GND at -0.1 · terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · PCB electrical contacts without schematic membership · Binary Eagle. Verify HYPHEN0 and -0 ground references and original terminal sets.

## HYPHEN0 · Ground access

Connect the common return · Exposes GND

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | -0.1, C1.2, C2.-, IC1.4 (GND), ICSP0.6, Q1.3 (E), Q2.3 (E), Q3.3 (E), Q4.3 (E), R2.1, R3.1, S1.1 (S) and 2 more in the pin evidence |

## +0 · Power rails

Exposes VCC

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.1, C2.+, IC1.8 (VCC), ICSP0.2, LED1.A, LED1.A2 (A1), LED2.A, LED2.A2 (A1), LED3.A, LED3.A2 (A1), LED4.A, LED4.A2 (A1) and 2 more in the pin evidence |

## -0 · Ground access

Connect the common return · Exposes GND

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.-, IC1.4 (GND), ICSP0.6, Q1.3 (E), Q2.3 (E), Q3.3 (E), Q4.3 (E), R2.1, R3.1, S1.1 (S), S1.2 (S1) and 2 more in the pin evidence |
