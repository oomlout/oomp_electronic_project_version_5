<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 13

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6e5095

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 2.13in Tri Color e Ink with EYESPI · 6e5095](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_with_eyespi_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5095&block=B3) | layout_001 | U2, C20, C21 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6e5095 B3">](circuit.svg)

Diagram from 6e5095 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6e5095 | U2 · IN | Input bypass · C20 10uF/16V · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5095&block=B3) |
| 6e5095 | U2 · OUT | Output bypass · C21 10uF/16V · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5095&block=B3) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [6e5095 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_with_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_6e5095`
<!-- block-examples:end -->
