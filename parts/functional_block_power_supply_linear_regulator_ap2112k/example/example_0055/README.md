<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 55

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c201c3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Trinket M0 · c201c3](../../../oomp_project_github_adafruit_adafruit_trinket_m0_pcb_trinket_m0_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c201c3&block=B5) | [layout_001](layout_001/README.md) | U1, C1, C8 | proposed |
| [Adafruit Py Ruler · 4ccab6](../../../oomp_project_github_adafruit_adafruit_py_ruler_pcb_adafruit_py_ruler_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ccab6&block=B9) | [layout_002](layout_002/README.md) | U1, C1, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c201c3 B5">](circuit.svg)

Diagram from c201c3 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c201c3 | U1 · IN | Input bypass · C1 10uF · VOUT to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c201c3&block=B5) |
| c201c3 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c201c3&block=B5) |
| 4ccab6 | U1 · IN | Input bypass · C1 10uF · VOUT to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ccab6&block=B9) |
| 4ccab6 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ccab6&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [4ccab6 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_py_ruler_pcb_adafruit_py_ruler_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_c201c3`
<!-- block-examples:end -->
