<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 3

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_113898

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Azure Wave Module Thing Plus AW CU488 · 113898](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=113898&block=B6) | [layout_001](layout_001/README.md) | U3, C10, C7, C1 | proposed |
| [Spark Fun Thing Plus NORA W306 · fc9a1c](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc9a1c&block=B9) | [layout_002](layout_002/README.md) | U3, C10, C7, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 113898 B6">](circuit.svg)

Diagram from 113898 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 113898 | U3 · IN | Input bypass · C7 1.0uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=113898&block=B6) |
| 113898 | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=113898&block=B6) |
| 113898 | U3 · OUT | Output bypass · C10 1.0uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=113898&block=B6) |
| fc9a1c | U3 · IN | Input bypass · C7 1.0uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc9a1c&block=B9) |
| fc9a1c | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc9a1c&block=B9) |
| fc9a1c | U3 · OUT | Output bypass · C10 1.0uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc9a1c&block=B9) |

## Components

XC6222B331MR-G, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [113898 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_113898`
<!-- block-examples:end -->
