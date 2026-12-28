<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 149

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e8310f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun RTK Express · e8310f](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B11) | [layout_001](layout_001/README.md) | U2, C5, C7, C2, C4, C6 | proposed |
| [Spark Fun RTK Express Plus · fd6c1b](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B12) | [layout_002](layout_002/README.md) | U2, C5, C7, C2, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e8310f B11">](circuit.svg)

Diagram from e8310f · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e8310f | U2 · IN | Input bypass · C6 1.0uF · VOUT to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B11) |
| e8310f | U2 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B11) |
| e8310f | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B11) |
| e8310f | U2 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B11) |
| e8310f | U2 · OUT | Output bypass · C7 0.1uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B11) |
| fd6c1b | U2 · IN | Input bypass · C6 1.0uF · VOUT to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B12) |
| fd6c1b | U2 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B12) |
| fd6c1b | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B12) |
| fd6c1b | U2 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B12) |
| fd6c1b | U2 · OUT | Output bypass · C7 0.1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B12) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [e8310f analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_e8310f`
<!-- block-examples:end -->
