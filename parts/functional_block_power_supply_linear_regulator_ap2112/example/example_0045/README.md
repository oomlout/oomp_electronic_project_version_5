<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 45

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e2fd1b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MCP2221 · e2fd1b](../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2fd1b&block=B4) | layout_001 | U2, C9, C1, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e2fd1b B4">](circuit.svg)

Diagram from e2fd1b · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e2fd1b | U2 · IN | Input bypass · C1 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2fd1b&block=B4) |
| e2fd1b | U2 · OUT | Output bypass · C10 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2fd1b&block=B4) |
| e2fd1b | U2 · OUT | Output bypass · C9 0.1uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2fd1b&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e2fd1b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_e2fd1b`
<!-- block-examples:end -->
