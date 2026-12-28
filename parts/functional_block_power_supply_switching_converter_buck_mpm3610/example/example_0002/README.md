<!-- block-examples:start -->
# Switching converter · MPM3610 · Example 2

[functional_block_power_supply_switching_converter_buck_mpm3610](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f5aa88

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit DC Power BFF · f5aa88](../../../oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1) | layout_001 | IC1, C1, C2, C3, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f5aa88 B1">](circuit.svg)

Diagram from f5aa88 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f5aa88 | IC1 · IN | Input bypass · C1 10uF/25V · 12V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1) |
| f5aa88 | IC1 · IN | Input bypass · C2 1uF/25V · 12V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1) |
| f5aa88 | IC1 · OUT | Output bypass · C3 22uF · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1) |
| f5aa88 | IC1 · OUT | Output bypass · C4 1uF/25V · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1) |
| f5aa88 | IC1 · OUT | Output bypass · C5 22uF · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1) |

## Components

MPM3610, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [f5aa88 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_mpm3610_adafruit_adaf_f5aa88`
<!-- block-examples:end -->
