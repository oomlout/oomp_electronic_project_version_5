<!-- block-examples:start -->
# Linear regulator · NCP718ASN500T1G · Example 5

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a893dc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Sparkle Motion WLED Friend · a893dc](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a893dc&block=B7) | layout_001 | U2, C8, C5, C6, C7 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a893dc B7">](circuit.svg)

Diagram from a893dc · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a893dc | U2 · IN | Input bypass · C5 22uF/25V · +24V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a893dc&block=B7) |
| a893dc | U2 · IN | Input bypass · C6 22uF/25V · +24V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a893dc&block=B7) |
| a893dc | U2 · IN | Input bypass · C7 22uF/25V · +24V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a893dc&block=B7) |
| a893dc | U2 · OUT | Output bypass · C8 10uF · +5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a893dc&block=B7) |

## Components

NCP718ASN500T1G, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [a893dc analysis](../../../../parts/oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_a893dc`
<!-- block-examples:end -->
