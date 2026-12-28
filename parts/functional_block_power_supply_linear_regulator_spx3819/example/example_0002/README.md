<!-- block-examples:start -->
# Linear regulator · SPX3819 · Example 2

[functional_block_power_supply_linear_regulator_spx3819](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a3a917

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ESP8266 Feather · a3a917](../../../oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B7) | layout_001 | U2, C2, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a3a917 B7">](circuit.svg)

Diagram from a3a917 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a3a917 | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B7) |
| a3a917 | U2 · OUT | Output bypass · C8 10µF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B7) |

## Components

SPX3819, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a3a917 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_spx3819_adafruit_adaf_a3a917`
<!-- block-examples:end -->
