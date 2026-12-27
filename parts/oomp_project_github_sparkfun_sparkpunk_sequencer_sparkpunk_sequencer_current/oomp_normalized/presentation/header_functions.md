# sparkpunk sequencer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Control voltage

IC3B feedback and output node.

[Highlight B92](functional_blocks.html#B92) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(IC3B--IN) | IC3.6 (-IN), IC3.7 (OUT), R28.P$2 (2) |

## JP2 · CV1

IC2A output through R10.

[Highlight B93](functional_blocks.html#B93) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R10-2) | R10.P$2 (2) |

## JP4 · CV2

IC2A output through R26.

[Highlight B94](functional_blocks.html#B94) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R26-2) | R26.P$2 (2) |

## JP1 · Gate

IC2B output through R15.

[Highlight B95](functional_blocks.html#B95) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R15-2) | R15.P$2 (2) |

## JP7 · Return

Ground shared by BAT1 and the analog and logic stages.

[Highlight B96](functional_blocks.html#B96) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT1.V-, C1.2, C2.2 (-), C3.2 (-), C4.2 (-), C5.2, C6.2, C7.2, C8.2, C9.-, C10.2, IC1.1 (GND) and 49 more in the pin evidence |

## JP100 · First step

STEP1 connects to the first IC6 output.

[Highlight B97](functional_blocks.html#B97) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | STEP1 | IC6.3 (Q0), Q100.2 (B) |

## JP1000 · Step 10

STEP10 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B98](functional_blocks.html#B98) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP400.1, JP500.1, JP600.1, JP700.1, JP800.1, JP900.1, SJ5.2 |
| 2 | STEP10 | IC6.11 (Q9), Q1000.2 (B) |

## JP200 · Step 2

STEP2 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B99](functional_blocks.html#B99) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP300.1, JP400.1, JP500.1, JP600.1, JP700.1, JP800.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP2 | IC6.2 (Q1), Q200.2 (B) |

## JP300 · Step 3

STEP3 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B100](functional_blocks.html#B100) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP400.1, JP500.1, JP600.1, JP700.1, JP800.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP3 | IC6.4 (Q2), Q300.2 (B) |

## JP400 · Step 4

STEP4 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B101](functional_blocks.html#B101) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP500.1, JP600.1, JP700.1, JP800.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP4 | IC6.7 (Q3), Q400.2 (B) |

## JP500 · Step 5

STEP5 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B102](functional_blocks.html#B102) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP400.1, JP600.1, JP700.1, JP800.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP5 | IC6.10 (Q4), Q500.2 (B) |

## JP600 · Step 6

STEP6 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B103](functional_blocks.html#B103) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP400.1, JP500.1, JP700.1, JP800.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP6 | IC6.1 (Q5), Q600.2 (B) |

## JP700 · Step 7

STEP7 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B104](functional_blocks.html#B104) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP400.1, JP500.1, JP600.1, JP800.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP7 | IC6.5 (Q6), Q700.2 (B) |

## JP800 · Step 8

STEP8 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B105](functional_blocks.html#B105) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP400.1, JP500.1, JP600.1, JP700.1, JP900.1, JP1000.1, SJ5.2 |
| 2 | STEP8 | IC6.6 (Q7), Q800.2 (B) |

## JP900 · Step 9

STEP9 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5.

[Highlight B106](functional_blocks.html#B106) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LASTSTEP | D1.A, JP200.1, JP300.1, JP400.1, JP500.1, JP600.1, JP700.1, JP800.1, JP1000.1, SJ5.2 |
| 2 | STEP9 | IC6.9 (Q8), Q900.2 (B) |

## JP3 · Tempo control

IC1 control input changes the timer threshold.

[Highlight B107](functional_blocks.html#B107) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(IC1-CON) | C8.1, IC1.5 (CON) |

## JP6 · Supply

VCC shared by the timer, logic and amplifiers.

[Highlight B108](functional_blocks.html#B108) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C5.1, C6.1, C7.1, C9.+, C11.1, D3.C, IC1.8 (VCC+), IC2.8 (V+), IC3.8 (V+), IC4.8 (V+), IC5.14 (VCC), IC6.16 (VCC) and 15 more in the pin evidence |
