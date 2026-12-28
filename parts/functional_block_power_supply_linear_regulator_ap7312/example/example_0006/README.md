<!-- block-examples:start -->
# Linear regulator · AP7312-1833W6-7 · Example 6

[functional_block_power_supply_linear_regulator_ap7312](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a88a2d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VS1053 Amp Feather Wing · a88a2d](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_amp_feather_wing_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88a2d&block=B5) | [layout_001](layout_001/README.md) | U2, C20, C6 | proposed |
| [Adafruit VS1053 Headphone Feather Wing · f6776d](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B3) | [layout_002](layout_002/README.md) | U2, C20, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a88a2d B5">](circuit.svg)

Diagram from a88a2d · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a88a2d | U2 · VIN | Input bypass · C20 10µF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88a2d&block=B5) |
| f6776d | U2 · VIN | Input bypass · C20 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B3) |

## Components

AP7312-1833W6-7, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a88a2d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_amp_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap7312_adafruit_adaf_a88a2d`
<!-- block-examples:end -->
