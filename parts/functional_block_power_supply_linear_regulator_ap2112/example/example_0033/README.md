<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 33

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_abf90f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather M4 Express CAN · abf90f](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B7) | layout_001 | U2, C8, C11 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on abf90f B7">](circuit.svg)

Diagram from abf90f · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| abf90f | U2 · OUT | Output bypass · C11 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B7) |
| abf90f | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B7) |

## Components

AP2112-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [abf90f analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_abf90f`
<!-- block-examples:end -->
