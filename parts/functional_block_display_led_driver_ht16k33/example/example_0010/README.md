<!-- block-examples:start -->
# Led driver · HT16K33_SOP28 · Example 10

[functional_block_display_led_driver_ht16k33](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7c3364

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.2in 7 segment · 7c3364](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_1_2in_7_segment_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c3364&block=B1) | layout_001 | U2, C1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7c3364 B1">](circuit.svg)

Diagram from 7c3364 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7c3364 | U2 · VDD | Local bypass · C1 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c3364&block=B1) |
| 7c3364 | U2 · VDD | Local bypass · C2 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c3364&block=B1) |
| 7c3364 | U2 · VDD | Local bypass · C3 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c3364&block=B1) |

## Components

HT16K33_SOP28, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7c3364 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_1_2in_7_segment_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_display_led_driver_ht16k33_adafruit_adaf_7c3364`
<!-- block-examples:end -->
