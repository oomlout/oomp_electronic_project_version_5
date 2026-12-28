<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGE · Example 53

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_336550

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Micro Mod Function SARA R5 · 336550](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_lte_gnss_function_board_u_blox_sara_r5_spark_fun_micro_mod_function_sara_r5_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) | layout_001 | U5, C25, C32, C23, C30, C21, C28 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 336550 B7">](circuit.svg)

Diagram from 336550 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 336550 | U5 · IN | Input bypass · C21 10uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) |
| 336550 | U5 · IN | Input bypass · C23 0.22uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) |
| 336550 | U5 · IN | Input bypass · C25 0.1uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) |
| 336550 | U5 · OUT | Output bypass · C28 4.7uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) |
| 336550 | U5 · OUT | Output bypass · C30 0.22uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) |
| 336550 | U5 · OUT | Output bypass · C32 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336550&block=B7) |

## Components

AP7361C-33FGE, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), 10uF, [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [336550 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_micro_mod_lte_gnss_function_board_u_blox_sara_r5_spark_fun_micro_mod_function_sara_r5_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_336550`
<!-- block-examples:end -->
