# sparkpunk · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP7 · Timer 1 capacitor

VCAP1 joins C3 to IC1 THR and TRIG.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCAP1 | C3.2, IC1.2 (THR), IC1.6 (TRIG), R3.P$1 (1) |

## JP1 · Timer 1 control

VCC2 is IC1 CV with C1 to ground.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC2 | C1.1, IC1.3 (CV) |

## JP2 · Timer 2 control

VCC1 is IC1 CV2 with C2 to ground.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC1 | C2.1, IC1.11 (CV2) |

## JP8 · External gate

D2 anode reaches the common reset path through D2.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(D2-PadA) | D2.A |

## JP15 · Battery return

Both contacts reach battery negative and circuit ground.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT1.V-, C1.2, C2.2, C3.1, C4.2, C5.2, C12.1, C13.2, C16.2, IC1.7 (GND), IC2.10 (R), IC2.4 (R) and 15 more in the pin evidence |

## JP17 · Battery return

Both contacts reach battery negative and circuit ground.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT1.V-, C1.2, C2.2, C3.1, C4.2, C5.2, C12.1, C13.2, C16.2, IC1.7 (GND), IC2.10 (R), IC2.4 (R) and 15 more in the pin evidence |

## JP9 · Mixer input

C6 and R6 couple this input to IC3A minus.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(C6--) | C6.2 (-) |

## JP3 · Timer 1 output

POT1 reaches IC1 OUT and RV1 wiper.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | POT1 | IC1.5 (OUT), RV1.P$1 (E), RV1.P$2 (S) |

## JP4 · Timer 1 resistance

RV1 end A reaches VCAP1 through R3.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R3-2) | R3.P$2 (2), RV1.P$3 (A) |

## JP5 · Timer 2 output

POT2 reaches IC1 OUT2 and RV2 wiper.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | POT2 | IC1.9 (OUT2), RV2.P$1 (E), RV2.P$2 (S) |

## JP6 · Timer 2 resistance

RV2 end A reaches THR2 and TRIG2 through R4.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R4-2) | R4.P$2 (2), RV2.P$3 (A) |

## JP10 · Filter feedback

IC3B minus reaches C11 and RV3.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(IC3B--IN) | C11.1, IC3.6 (-IN), RV3.B1 (E), RV3.B2 (S) |

## JP11 · Filter capacitor node

Both pads share the RV3A net with C12 and C13. RV3A endpoints and wiper share the same node.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(RV3A-E) | C12.2, C13.1, JP12.1, RV3.A1 (E), RV3.A2 (S), RV3.B3 (A) |

## JP12 · Filter capacitor node

Both pads share the RV3A net with C12 and C13. RV3A endpoints and wiper share the same node.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(RV3A-E) | C12.2, C13.1, JP11.1, RV3.A1 (E), RV3.A2 (S), RV3.B3 (A) |

## JP13 · Filter output

FILT-OUT reaches IC3B output and RV4.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | FILT-OUT | C11.2, IC3.7 (OUT), RV3.A3 (A), RV4.P$3 (A) |

## JP14 · Jack switch

SPK reaches tip switch TSH. Plug state unknown.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-PadTSH) | J1.TSH |

## JP16 · Switched supply

VCC after S6 and D3 supplies the ICs.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C5.1, C16.1, D3.C, IC1.14 (VCC), IC2.14 (VCC), IC3.8 (V+), IC4.8 (V+), R1.P$2 (2), R2.P$2 (2), R12.P$2 (2), S5.4 (1) |
