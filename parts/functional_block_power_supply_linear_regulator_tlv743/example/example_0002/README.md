<!-- block-examples:start -->
# Linear regulator · TLV74328 · Example 2

[functional_block_power_supply_linear_regulator_tlv743](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_5b44ab_b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OV5640 Breakout · 5b44ab](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B4) | layout_001 | U2, C5, C2, C3, C9 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5b44ab B4">](circuit.svg)

Diagram from 5b44ab · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5b44ab | U2 · IN | Input bypass · C2 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B4) |
| 5b44ab | U2 · OUT | Output bypass · C3 10uF · 2.8V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B4) |
| 5b44ab | U2 · OUT | Output bypass · C5 0.1uF · 2.8V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B4) |
| 5b44ab | U2 · OUT | Output bypass · C9 10uF · 2.8V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B4) |

## Components

TLV74328, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [5b44ab analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_tlv743_adafruit_adaf_5b44ab_b4`
<!-- block-examples:end -->
