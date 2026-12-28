<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 44

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e2d1f7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit HUZZAH32 ESP32 Feather · e2d1f7](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B8) | layout_001 | U2, C2, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e2d1f7 B8">](circuit.svg)

Diagram from e2d1f7 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e2d1f7 | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B8) |
| e2d1f7 | U2 · OUT | Output bypass · C8 10µF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e2d1f7 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_e2d1f7`
<!-- block-examples:end -->
