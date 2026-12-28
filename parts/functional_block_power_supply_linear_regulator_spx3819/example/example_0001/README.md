<!-- block-examples:start -->
# Linear regulator · SPX3819-3.3 · Example 1

[functional_block_power_supply_linear_regulator_spx3819](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_512806

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather 32u4 Adalogger · 512806](../../../oomp_project_github_adafruit_adafruit_feather_32u4_adalogger_pcb_adafruit_feather_32u4_adalogger_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=512806&block=B8) | [layout_001](layout_001/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather 32u4 Basic · 69c69d](../../../oomp_project_github_adafruit_adafruit_feather_32u4_basic_proto_pcb_adafruit_feather_32u4_basic_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B7) | [layout_002](layout_002/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather 32u4 Bluefruit LE · cfb632](../../../oomp_project_github_adafruit_adafruit_feather_32u4_bluefruit_le_pcb_adafruit_feather_32u4_bluefruit_le_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B9) | [layout_003](layout_003/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather M0 Adalogger · 4da17b](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4da17b&block=B8) | [layout_004](layout_004/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather M0 Basic · e2d77b](../../../oomp_project_github_adafruit_adafruit_feather_m0_basic_proto_pcb_adafruit_feather_m0_basic_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d77b&block=B7) | [layout_004](layout_004/README.md) | U2, C8, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 512806 B8">](circuit.svg)

Diagram from 512806 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 512806 | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=512806&block=B8) |
| 512806 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=512806&block=B8) |
| 69c69d | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B7) |
| 69c69d | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B7) |
| cfb632 | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B9) |
| cfb632 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B9) |
| 4da17b | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4da17b&block=B8) |
| 4da17b | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4da17b&block=B8) |
| e2d77b | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d77b&block=B7) |
| e2d77b | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d77b&block=B7) |

## Components

SPX3819-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [512806 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_32u4_adalogger_pcb_adafruit_feather_32u4_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_spx3819_adafruit_adaf_512806`
<!-- block-examples:end -->
