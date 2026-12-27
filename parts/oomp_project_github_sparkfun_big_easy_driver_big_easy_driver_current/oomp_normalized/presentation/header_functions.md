# Big Easy Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Motor supply

Pin 2 feeds D1 to V+. Pin 1 is GND. JP7 shares the pair.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C7.2, C8.2, C9.2, C10.2, C14.-, IC1.P$18 (GND), IC1.P$29 (GND_PAD), IC1.P$3 (GND), JP7.1, JP12.2 and 9 more in the pin evidence |
| 2 | N$1 | D1.A, JP7.2 |

## JP6 · Enable and mode

ENABLE and MS1 reach IC1 and JP13.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ENABLE | IC1.P$2 (ENABLE), JP13.1, R10.1 |
| 2 | MS1 | IC1.P$9 (MS1), JP13.2, R1.1 |

## JP10 · Stepper modes

MS2, MS3, RESET and SLEEP reach IC1 and JP11.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MS2 | IC1.P$10 (MS2), JP11.1, R2.1 |
| 2 | MS3 | IC1.P$11 (MS3), JP11.2, R3.1 |
| 3 | RESET | IC1.P$12 (RESET), JP11.3, R5.1 |
| 4 | SLEEP | IC1.P$14 (SLEEP), JP11.4, R4.1 |

## JP14 · Step and direction

DIR_IN and STEP_IN reach IC1 via R14 and R15. VCC and GND are separate contacts.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | DIR_IN | JP12.4, R14.1 |
| 2 | GND | C1.2, C2.2, C7.2, C8.2, C9.2, C10.2, C14.-, IC1.P$18 (GND), IC1.P$29 (GND_PAD), IC1.P$3 (GND), JP1.1, JP7.1 and 9 more in the pin evidence |
| 3 | STEP_IN | JP12.3, R15.1 |
| 1 | VCC | APWR0.2, C2.1, C7.1, IC1.P$15 (VDD), JP12.1, R1.2, R2.2, R3.2, R4.2, R5.2, R9.2, R11.2 and 2 more in the pin evidence |

## JP3 · Winding outputs

COILA± and COILB± reach IC1 and parallel JP5.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | COILA+ | IC1.P$21 (OUT1B), JP5.4 |
| 3 | COILA- | IC1.P$24 (OUT1A), JP5.3 |
| 1 | COILB+ | IC1.P$1 (OUT2B), JP5.1 |
| 2 | COILB- | IC1.P$26 (OUT2A), JP5.2 |
