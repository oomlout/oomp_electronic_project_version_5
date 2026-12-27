# Easy Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Motor supply

V+ reaches IC1 and the IC2 regulator. GND returns both.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.-, C4.2, C5.2, IC1.18 (GND3), IC1.19 (GND4), IC1.6 (GND1), IC1.7 (GND2), JP2.1, JP4.2, PWR_LED0.C and 11 more in the pin evidence |
| 2 | V+ | C1.1, C3.+, IC1.20 (LOAD_SUPPLY1), IC1.5 (LOAD_SUPPLY2), IC2.3 (IN) |

## JP4 · Logic rail

VCC and GND reach IC1. SJ1 can link VCC to 5V_ALT.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.-, C4.2, C5.2, IC1.18 (GND3), IC1.19 (GND4), IC1.6 (GND1), IC1.7 (GND2), JP1.1, JP2.1, PWR_LED0.C and 11 more in the pin evidence |
| 1 | VCC | C2.1, IC1.14 (LOGIC_SUPPLY), R9.2, R10.2, R11.2, R12.2, R14.2, R15.2, R16.1 (CCW), SJ1.2 |

## JP5 · Mode and sleep

MS1 and SLEEP reach IC1 with R14 and R11 pull-ups.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MS1 | IC1.12 (MS1), R14.1 |
| 2 | SLEEP | IC1.3 (/SLEEP), R11.1 |

## JP6 · Mode and enable

MS2 and ENABLE reach IC1 with R10 and R13 bias.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ENABLE | IC1.15 (/ENABLE), R13.2 |
| 2 | MS2 | IC1.13 (MS2), R10.1 |

## JP7 · Decay and reset

PFD reaches R12 and R17. RESET has R15 to VCC.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PFD | IC1.24 (PFD), R12.1, R17.2 |
| 2 | RESET | IC1.22 (/RESET), R15.1 |

## JP2 · Step and direction

DIR_IN and STEP_IN reach IC1 via R18 and R19. R20 and R21 bias the inputs.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DIR_IN | R18.2, R20.2 |
| 1 | GND | C1.2, C2.2, C3.-, C4.2, C5.2, IC1.18 (GND3), IC1.19 (GND4), IC1.6 (GND1), IC1.7 (GND2), JP1.1, JP4.2, PWR_LED0.C and 11 more in the pin evidence |
| 2 | STEP_IN | R19.2, R21.2 |

## JP3 · Winding outputs

OUT1A, OUT1B, OUT2A and OUT2B connect to IC1.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | OUT1A | IC1.16 (OUT1A) |
| 4 | OUT1B | IC1.21 (OUT1B) |
| 1 | OUT2A | IC1.9 (OUT2A) |
| 2 | OUT2B | IC1.4 (OUT2B) |
