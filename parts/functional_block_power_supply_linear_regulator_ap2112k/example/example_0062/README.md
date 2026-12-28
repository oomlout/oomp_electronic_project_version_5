<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 62

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e47843

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Gemma M0 · e47843](../../../oomp_project_github_adafruit_adafruit_gemma_m0_pcb_adafruit_gemma_m0_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B5) | layout_001 | U1, C1, C8, C2 | proposed |
| [Gemma M0 Py Con · ab3b8c](../../../oomp_project_github_adafruit_circuit_python_badge_readme_gemma_m0_py_con_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B5) | layout_001 | U1, C1, C8, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e47843 B5">](circuit.svg)

Diagram from e47843 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e47843 | U1 · IN | Input bypass · C1 10uF · VOUT to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B5) |
| e47843 | U1 · OUT | Output bypass · C2 1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B5) |
| e47843 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B5) |
| ab3b8c | U1 · IN | Input bypass · C1 10uF · VOUT to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B5) |
| ab3b8c | U1 · OUT | Output bypass · C2 1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B5) |
| ab3b8c | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [e47843 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_gemma_m0_pcb_adafruit_gemma_m0_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_e47843`
<!-- block-examples:end -->
