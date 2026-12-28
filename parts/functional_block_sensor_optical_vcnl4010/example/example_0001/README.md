<!-- block-examples:start -->
# Optical sensor · VCNL4010 · Example 1

[functional_block_sensor_optical_vcnl4010](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_1edd22

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [VCNL4010 · 1edd22](../../../oomp_project_github_adafruit_adafruit_vcnl40_x0_pcb_vcnl4010_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1edd22&block=B3) | layout_001 | U1, C3, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1edd22 B3">](circuit.svg)

Diagram from 1edd22 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1edd22 | U1 · VDD | Local bypass · C1 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1edd22&block=B3) |
| 1edd22 | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1edd22&block=B3) |

## Components

VCNL4010, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [1edd22 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vcnl40_x0_pcb_vcnl4010_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_vcnl4010_adafruit_adaf_1edd22`
<!-- block-examples:end -->
