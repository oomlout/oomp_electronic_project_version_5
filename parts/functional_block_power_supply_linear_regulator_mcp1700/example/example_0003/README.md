<!-- block-examples:start -->
# Linear regulator · MCP1700T-3302E-TT · Example 3

[functional_block_power_supply_linear_regulator_mcp1700](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · electrolama / elec_72705e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Tiny Reflow Controller · 72705e](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72705e&block=B6) | layout_001 | U2, C4, C6, C12, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 72705e B6">](circuit.svg)

Diagram from 72705e · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 72705e | U2 · VIN | Input bypass · C12 10uF 16V X5R · 5V0 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72705e&block=B6) |
| 72705e | U2 · VIN | Input bypass · C4 100nF · 5V0 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72705e&block=B6) |
| 72705e | U2 · VOUT | Output bypass · C5 10uF 16V X5R · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72705e&block=B6) |
| 72705e | U2 · VOUT | Output bypass · C6 100nF · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72705e&block=B6) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [72705e analysis](../../../../parts/oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mcp1700_electrolama_elec_72705e`
<!-- block-examples:end -->
