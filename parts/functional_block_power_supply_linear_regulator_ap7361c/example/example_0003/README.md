<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGE · Example 3

[functional_block_power_supply_linear_regulator_ap7361c](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_eaa3a9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Micro Mod Input and Display Carrier · eaa3a9](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B4) | layout_001 | U5, R5, D1, MEAS0, UNK3V3_EN0, C1, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on eaa3a9 B4">](circuit.svg)

Diagram from eaa3a9 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| eaa3a9 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B4) |
| eaa3a9 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND (inferred, 3.39 mm) | [B27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B27) |
| eaa3a9 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B4) |

## Components

AP7361C-33FGE, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), 3.3V, JUMPER-COMBO_2_NC_TRACE, JUMPER-SMT_2_NO_SILK, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [eaa3a9 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap7361c_sparkfun_spar_eaa3a9`
<!-- block-examples:end -->
