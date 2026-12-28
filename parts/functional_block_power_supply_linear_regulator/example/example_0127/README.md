<!-- block-examples:start -->
# Linear regulator · AP7361C-3.3V · Example 127

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_fbd999

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Timing GNSS Breakout - mosaic-T · fbd999](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbd999&block=B8) | layout_001 | U4, C16, C17, C15, C18 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fbd999 B8">](circuit.svg)

Diagram from fbd999 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fbd999 | U4 · VIN | Input bypass · C15 10uF · 5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbd999&block=B8) |
| fbd999 | U4 · VIN | Input bypass · C16 1.0uF · 5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbd999&block=B8) |
| fbd999 | U4 · VOUT | Output bypass · C17 1.0uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbd999&block=B8) |
| fbd999 | U4 · VOUT | Output bypass · C18 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbd999&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [fbd999 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_fbd999`
<!-- block-examples:end -->
