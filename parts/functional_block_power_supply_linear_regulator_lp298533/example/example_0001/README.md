<!-- block-examples:start -->
# Linear regulator · LP2985-3.3v · Example 1

[functional_block_power_supply_linear_regulator_lp298533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c3475d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [adafruit flora mainboard · c3475d](../../../oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B10) | layout_001 | IC2, C4, C5, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c3475d B10">](circuit.svg)

Diagram from c3475d · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c3475d | IC2 · VIN | Input bypass · C4 10uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B10) |
| c3475d | IC2 · VIN | Input bypass · C5 10uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B10) |
| c3475d | IC2 · VOUT | Output bypass · C7 10uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B10) |

## Components

LP2985-3.3v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c3475d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp298533_adafruit_adaf_c3475d`
<!-- block-examples:end -->
