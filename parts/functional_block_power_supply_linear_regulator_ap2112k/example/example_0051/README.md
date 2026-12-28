<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 51

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b95aa8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit e Ink Breakout Friend · b95aa8](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B3) | layout_001 | U2, C20, C21, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b95aa8 B3">](circuit.svg)

Diagram from b95aa8 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b95aa8 | U2 · IN | Input bypass · C20 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B3) |
| b95aa8 | U2 · OUT | Output bypass · C1 1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B3) |
| b95aa8 | U2 · OUT | Output bypass · C21 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B3) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [b95aa8 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_b95aa8`
<!-- block-examples:end -->
