<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 21

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6d7cd2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Py Gamer · 6d7cd2](../../../oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B10) | layout_001 | U2, C5, C8, C7 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6d7cd2 B10">](circuit.svg)

Diagram from 6d7cd2 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6d7cd2 | U2 · OUT | Output bypass · C5 10uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B10) |
| 6d7cd2 | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B10) |
| 6d7cd2 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [6d7cd2 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_6d7cd2`
<!-- block-examples:end -->
