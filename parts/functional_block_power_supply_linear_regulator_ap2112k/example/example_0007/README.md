<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 7

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_181d79

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit QT Py · 181d79](../../../oomp_project_github_adafruit_adafruit_qt_py_pcb_adafruit_qt_py_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B5) | layout_001 | U1, C1, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 181d79 B5">](circuit.svg)

Diagram from 181d79 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 181d79 | U1 · IN | Input bypass · C1 10uF · +5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B5) |
| 181d79 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [181d79 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_pcb_adafruit_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_181d79`
<!-- block-examples:end -->
