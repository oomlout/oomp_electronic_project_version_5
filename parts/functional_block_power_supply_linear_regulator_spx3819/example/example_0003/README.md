<!-- block-examples:start -->
# Linear regulator · SPX3819 · Example 3

[functional_block_power_supply_linear_regulator_spx3819](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b5d738

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit HUZZAH ESP8266 Basic Breakout · b5d738](../../../oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5d738&block=B5) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b5d738 B5">](circuit.svg)

Diagram from b5d738 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b5d738 | U1 · IN | Input bypass · C2 10uF · Net-(U1-IN) to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5d738&block=B5) |
| b5d738 | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5d738&block=B5) |

## Components

SPX3819, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b5d738 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_spx3819_adafruit_adaf_b5d738`
<!-- block-examples:end -->
