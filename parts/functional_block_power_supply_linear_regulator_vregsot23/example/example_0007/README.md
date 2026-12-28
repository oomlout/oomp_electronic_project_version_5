<!-- block-examples:start -->
# Linear regulator · TLV74315 · Example 7

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_db9d54

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pi Cowbell Camera Breakout · db9d54](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) | layout_001 | U1, C8, C9, C1, C13, C14, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on db9d54 B5">](circuit.svg)

Diagram from db9d54 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| db9d54 | U1 · IN | Input bypass · C1 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) |
| db9d54 | U1 · IN | Input bypass · C2 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) |
| db9d54 | U1 · OUT | Output bypass · C13 10uF · 1.5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) |
| db9d54 | U1 · OUT | Output bypass · C14 10uF · 1.5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) |
| db9d54 | U1 · OUT | Output bypass · C8 0.1uF · 1.5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) |
| db9d54 | U1 · OUT | Output bypass · C9 1.0uF · 1.5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5) |

## Components

TLV74315, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [db9d54 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_db9d54`
<!-- block-examples:end -->
