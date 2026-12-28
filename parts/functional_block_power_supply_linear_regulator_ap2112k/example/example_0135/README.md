<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 135

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c6254f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun NEO M8 U · c6254f](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_m8_u_spark_fun_neo_m8_u_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6254f&block=B7) | [layout_001](layout_001/README.md) | U2, C2, C4 | proposed |
| [2 DBarcode Scanner · 5e9350](../../../oomp_project_github_sparkfun_2_d_barcode_scanner_breakout_2_dbarcode_scanner_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e9350&block=B5) | [layout_002](layout_002/README.md) | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c6254f B7">](circuit.svg)

Diagram from c6254f · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c6254f | U2 · IN | Input bypass · C2 1.0uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6254f&block=B7) |
| c6254f | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6254f&block=B7) |
| 5e9350 | U1 · IN | Input bypass · C1 1.0uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e9350&block=B5) |
| 5e9350 | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e9350&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [c6254f analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_u_blox_neo_m8_u_spark_fun_neo_m8_u_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_c6254f`
<!-- block-examples:end -->
