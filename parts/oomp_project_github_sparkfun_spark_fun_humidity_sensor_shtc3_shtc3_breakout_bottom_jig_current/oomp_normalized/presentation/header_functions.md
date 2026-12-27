# SHTC3 Breakout Bottom Jig · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Original Eagle board has 67 layer 19 airwires and 40 multiple-contact groups but no traces, vias or zones. Recover routed fixture CAD and verify switch and probe connections.

## J3 · Isolated fixture pads

Only GND is shared. SCL, SDA and 3.3V are separate from TARGET_SCL, TARGET_SDA and 3.3V_POWER.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | — |
| 1 | GND | MT_FAIL0.C, MT_PASS0.C, PROGRAM0.C, PT_FAIL0.C, PT_PASS0.C, S0.C, S1.C, S2.C, S3.C, S4.C, U1.1 (GND), U1.31 (GND) and 2 more in the pin evidence |
| 4 | SCL | — |
| 3 | SDA | — |
