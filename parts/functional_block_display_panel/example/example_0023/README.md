<!-- block-examples:start -->
# Panel · LS013B4DN04 · Example 23

[functional_block_display_panel](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7b6d64

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 2.7in Sharp Memory Display · 7b6d64](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B3) | layout_001 | IC1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7b6d64 B3">](circuit.svg)

Diagram from 7b6d64 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7b6d64 | IC1 · VDDA | Local bypass · C2 1µF · AVDD to AGND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B3) |
| 7b6d64 | IC1 · VDD | Local bypass · C3 1µF · 5.0V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B3) |

## Components

LS013B4DN04, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [7b6d64 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_display_panel_adafruit_adaf_7b6d64`
<!-- block-examples:end -->
