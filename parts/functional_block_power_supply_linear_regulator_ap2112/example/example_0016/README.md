<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 16

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_472399

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro THM+LDO CP2104 · 472399](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=472399&block=B7) | layout_001 | U4, C13, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 472399 B7">](circuit.svg)

Diagram from 472399 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 472399 | U4 · IN | Input bypass · C2 0.1uF · +5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=472399&block=B7) |
| 472399 | U4 · OUT | Output bypass · C13 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=472399&block=B7) |
| 472399 | U4 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=472399&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [472399 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_472399`
<!-- block-examples:end -->
