<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 25

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e347ff

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MPR121 Capacitive Touch Shield · e347ff](../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e347ff&block=B4) | layout_001 | U4, C2, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e347ff B4">](circuit.svg)

Diagram from e347ff · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e347ff | U4 · IN | Input bypass · C5 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e347ff&block=B4) |
| e347ff | U4 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e347ff&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e347ff analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_e347ff`
<!-- block-examples:end -->
