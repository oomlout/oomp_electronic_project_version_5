<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 7

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_44c9bf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Color Newxie TFT Display · 44c9bf](../../../oomp_project_github_adafruit_adafruit_color_newxie_tft_display_pcb_adafruit_color_newxie_tft_display_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44c9bf&block=B4) | layout_001 | U2, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 44c9bf B4">](circuit.svg)

Diagram from 44c9bf · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 44c9bf | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44c9bf&block=B4) |
| 44c9bf | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND (inferred, 2.07 mm) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44c9bf&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [44c9bf analysis](../../../../parts/oomp_project_github_adafruit_adafruit_color_newxie_tft_display_pcb_adafruit_color_newxie_tft_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_44c9bf`
<!-- block-examples:end -->
