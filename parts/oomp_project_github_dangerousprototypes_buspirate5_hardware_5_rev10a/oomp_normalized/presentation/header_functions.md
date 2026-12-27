# buspirate5_hardware · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U402 logic family, U403 adjustable regulator, LMV321 versus LMV331, shift logic and SI2301 parts before assembly.

## J301 · Bus interface

BPIO0 to BPIO7 share J302. Check U301 to U308 direction, PULLUP_EN and VREF_VOUT before connecting.

[Highlight B137](functional_blocks.html#B137) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BPIO0 | RN312.1 (R1.1), RN318.8 (R1.8), J302.1 (Pin_1), RN305.1 (R1.1) |
| 3 | BPIO1 | RN312.2 (R1.1), RN318.7 (R1.8), J302.2 (Pin_2), RN305.2 (R1.1) |
| 4 | BPIO2 | RN312.3 (R1.1), RN318.6 (R1.8), J302.3 (Pin_3), RN305.3 (R1.1) |
| 5 | BPIO3 | RN312.4 (R1.1), RN318.5 (R1.8), J302.4 (Pin_4), RN305.4 (R1.1) |
| 6 | BPIO4 | RN311.1 (R1.1), RN317.8 (R1.8), J302.5 (Pin_5), RN309.1 (R1.1) |
| 7 | BPIO5 | RN311.2 (R1.1), RN317.7 (R1.8), J302.6 (Pin_6), RN309.2 (R1.1) |
| 8 | BPIO6 | RN311.3 (R1.1), RN317.6 (R1.8), J302.7 (Pin_7), RN309.3 (R1.1) |
| 9 | BPIO7 | RN311.4 (R1.1), RN317.5 (R1.8), J302.8 (Pin_8), RN309.4 (R1.1) |
| 10 | GND | C403.1, C405.1, C406.2, C501.1, C502.1, C503.1, C504.1, C506.2, C507.1, C508.1, C509.1, C510.1 and 162 more in the pin evidence |
| 1 | VREF_VOUT | Q300.2 (S), Q301.2 (S), Q302.2 (S), Q303.2 (S), Q304.2 (S), Q305.2 (S), Q306.2 (S), Q307.2 (S), R319.2, Q401.1 (E1), Q402.2 (S), C304.1 and 16 more in the pin evidence |

## J201 · SWD debug

SWCLK and SWDIO reach U103 with ground. This socket omits target power.

[Highlight B138](functional_blocks.html#B138) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C403.1, C405.1, C406.2, C501.1, C502.1, C503.1, C504.1, C506.2, C507.1, C508.1, C509.1, C510.1 and 162 more in the pin evidence |
| 3 | SWCLK | U103.24 (SWCLK) |
| 2 | SWDIO | U103.25 (SWD) |
