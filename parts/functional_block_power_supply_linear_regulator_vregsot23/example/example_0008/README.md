<!-- block-examples:start -->
# Linear regulator · TLV74328 · Example 8

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_db9d54_b6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pi Cowbell Camera Breakout · db9d54](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6) | layout_001 | U2, C4, C6, C10, C12, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on db9d54 B6">](circuit.svg)

Diagram from db9d54 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| db9d54 | U2 · IN | Input bypass · C12 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6) |
| db9d54 | U2 · IN | Input bypass · C4 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6) |
| db9d54 | U2 · OUT | Output bypass · C10 10uF · 2.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6) |
| db9d54 | U2 · OUT | Output bypass · C3 10uF · 2.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6) |
| db9d54 | U2 · OUT | Output bypass · C6 0.1uF · 2.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6) |

## Components

TLV74328, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [db9d54 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_db9d54_b6`
<!-- block-examples:end -->
