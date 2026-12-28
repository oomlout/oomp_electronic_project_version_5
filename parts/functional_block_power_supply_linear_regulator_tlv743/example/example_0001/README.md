<!-- block-examples:start -->
# Linear regulator · TLV74315 · Example 1

[functional_block_power_supply_linear_regulator_tlv743](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_5b44ab

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OV5640 Breakout · 5b44ab](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3) | layout_001 | U1, C7, C8, C10, C11, C13 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5b44ab B3">](circuit.svg)

Diagram from 5b44ab · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5b44ab | U1 · IN | Input bypass · C11 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3) |
| 5b44ab | U1 · OUT | Output bypass · C10 10uF · 1.5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3) |
| 5b44ab | U1 · OUT | Output bypass · C13 10uF · 1.5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3) |
| 5b44ab | U1 · OUT | Output bypass · C7 0.1uF · 1.5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3) |
| 5b44ab | U1 · OUT | Output bypass · C8 1.0uF · 1.5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3) |

## Components

TLV74315, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [5b44ab analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_tlv743_adafruit_adaf_5b44ab`
<!-- block-examples:end -->
