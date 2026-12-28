<!-- block-examples:start -->
# Linear regulator · AP2112-3.3K · Example 9

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3ac638

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit I2 S Audio UDA1334 Bonnet · 3ac638](../../../oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B5) | layout_001 | U2, C11, C13 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3ac638 B5">](circuit.svg)

Diagram from 3ac638 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3ac638 | U2 · IN | Input bypass · C11 10uF · 5.0V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B5) |
| 3ac638 | U2 · OUT | Output bypass · C13 10uF · VDD to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B5) |

## Components

AP2112-3.3K, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3ac638 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_3ac638`
<!-- block-examples:end -->
