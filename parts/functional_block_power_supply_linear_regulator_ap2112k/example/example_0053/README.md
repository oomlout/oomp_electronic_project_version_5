<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 53

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c074e0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Circuit Playground Express · c074e0](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c074e0&block=B8) | [layout_001](layout_001/README.md) | U3, C4, C5 | proposed |
| [Adafruit Circuit Playground Bluefruit · 8d11ce](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B10) | [layout_002](layout_002/README.md) | U3, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c074e0 B8">](circuit.svg)

Diagram from c074e0 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c074e0 | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c074e0&block=B8) |
| c074e0 | U3 · IN | Input bypass · C5 1uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c074e0&block=B8) |
| 8d11ce | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B10) |
| 8d11ce | U3 · IN | Input bypass · C5 1uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [c074e0 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_c074e0`
<!-- block-examples:end -->
