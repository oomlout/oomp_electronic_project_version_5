<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 37

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c14ced

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Air Lift Shield · c14ced](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B3) | layout_001 | IC4, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c14ced B3">](circuit.svg)

Diagram from c14ced · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c14ced | IC4 · VIN | Input bypass · C3 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B3) |
| c14ced | IC4 · VOUT | Output bypass · C1 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B3) |

## Components

AP2112-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c14ced analysis](../../../../parts/oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_c14ced`
<!-- block-examples:end -->
