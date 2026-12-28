<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 30

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_9c8c5a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Py Portal Pynt · 9c8c5a](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8) | layout_001 | U1, C11, C13, C2, C20, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9c8c5a B8">](circuit.svg)

Diagram from 9c8c5a · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9c8c5a | U1 · IN | Input bypass · C2 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8) |
| 9c8c5a | U1 · IN | Input bypass · C20 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8) |
| 9c8c5a | U1 · OUT | Output bypass · C11 .1u · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8) |
| 9c8c5a | U1 · OUT | Output bypass · C13 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8) |
| 9c8c5a | U1 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [9c8c5a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_9c8c5a`
<!-- block-examples:end -->
