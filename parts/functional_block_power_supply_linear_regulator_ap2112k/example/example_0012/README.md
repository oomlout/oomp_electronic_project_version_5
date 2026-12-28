<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 12

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2b5c6e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 2.7in Tri Color e Ink Display with EYESPI · 2b5c6e](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_with_eyespi_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b5c6e&block=B3) | layout_001 | U2, C15, C20, C21 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2b5c6e B3">](circuit.svg)

Diagram from 2b5c6e · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2b5c6e | U2 · IN | Input bypass · C20 10uF/16V · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b5c6e&block=B3) |
| 2b5c6e | U2 · OUT | Output bypass · C15 10uF/16V · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b5c6e&block=B3) |
| 2b5c6e | U2 · OUT | Output bypass · C21 10uF/16V · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b5c6e&block=B3) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [2b5c6e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_with_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_2b5c6e`
<!-- block-examples:end -->
