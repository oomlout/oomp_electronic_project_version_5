<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 3

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_4cf6f1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 DVI · 4cf6f1](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cf6f1&block=B10) | layout_001 | U2, C4, C15 | proposed |
| [Adafruit Feather RP2040 RFM · 22118c](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_rfm_pcb_adafruit_feather_rp2040_rfm_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22118c&block=B6) | layout_001 | U2, C4, C15 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4cf6f1 B10">](circuit.svg)

Diagram from 4cf6f1 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4cf6f1 | U2 · OUT | Output bypass · C15 1uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cf6f1&block=B10) |
| 4cf6f1 | U2 · OUT | Output bypass · C4 10uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cf6f1&block=B10) |
| 22118c | U2 · OUT | Output bypass · C15 1uF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22118c&block=B6) |
| 22118c | U2 · OUT | Output bypass · C4 10uF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22118c&block=B6) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [4cf6f1 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_adafruit_adaf_4cf6f1`
<!-- block-examples:end -->
