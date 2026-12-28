<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 19

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a605ed

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit GPS Logger Shield · a605ed](../../../oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B4) | layout_001 | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a605ed B4">](circuit.svg)

Diagram from a605ed · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a605ed | U2 · IN | Input bypass · C3 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B4) |
| a605ed | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a605ed analysis](../../../../parts/oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_a605ed`
<!-- block-examples:end -->
