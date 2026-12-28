<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 143

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_dc4543

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Shifting micro SD · dc4543](../../../oomp_project_github_sparkfun_shifting_micro_sd_shifting_micro_sd_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B1) | layout_001 | U2, C4, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dc4543 B1">](circuit.svg)

Diagram from dc4543 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dc4543 | U2 · IN | Input bypass · C1 1.0uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B1) |
| dc4543 | U2 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B1) |
| dc4543 | U2 · OUT | Output bypass · C4 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B1) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [dc4543 analysis](../../../../parts/oomp_project_github_sparkfun_shifting_micro_sd_shifting_micro_sd_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_dc4543`
<!-- block-examples:end -->
