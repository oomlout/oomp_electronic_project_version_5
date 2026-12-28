<!-- block-examples:start -->
# Linear regulator · AP2112-3.3K · Example 27

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8b2f51

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather 32u4 FONA · 8b2f51](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8b2f51&block=B7) | layout_001 | U2, C8, C7 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8b2f51 B7">](circuit.svg)

Diagram from 8b2f51 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8b2f51 | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8b2f51&block=B7) |
| 8b2f51 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8b2f51&block=B7) |

## Components

AP2112-3.3K, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [8b2f51 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_8b2f51`
<!-- block-examples:end -->
