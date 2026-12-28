<!-- block-examples:start -->
# Linear regulator · AP2112-3.3V · Example 54

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f86e88

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Red Five · f86e88](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B12) | layout_001 | U3, C16, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f86e88 B12">](circuit.svg)

Diagram from f86e88 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f86e88 | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B12) |
| f86e88 | U3 · OUT | Output bypass · C16 1.0uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B12) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 10uF

First listed board · [f86e88 analysis](../../../../parts/oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_sparkfun_spar_f86e88`
<!-- block-examples:end -->
