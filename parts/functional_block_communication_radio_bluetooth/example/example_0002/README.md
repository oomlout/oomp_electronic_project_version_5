<!-- block-examples:start -->
# Radio · MBT40 · Example 2

[functional_block_communication_radio_bluetooth](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_47254b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Bluefruit LE Micro · 47254b](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B11) | layout_001 | U1 | proposed |
| [Adafruit Feather 32u4 Bluefruit LE · cfb632](../../../oomp_project_github_adafruit_adafruit_feather_32u4_bluefruit_le_pcb_adafruit_feather_32u4_bluefruit_le_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B13) | layout_001 | U1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 47254b B11">](circuit.svg)

Diagram from 47254b · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 47254b | U1 · AVDD | Local bypass · C2 1uF · +3V3 to GND (inferred, 3.47 mm) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B18) |
| cfb632 | U1 · AVDD | Local bypass · C2 1uF · +3V3 to GND (inferred, 2.24 mm) | [B19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B19) |
| cfb632 | U1 · VDD | Local bypass · C9 10uF · +3V3 to GND (inferred, 2.25 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B17) |

## Components

MBT40

First listed board · [47254b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_radio_bluetooth_adafruit_adaf_47254b`
<!-- block-examples:end -->
