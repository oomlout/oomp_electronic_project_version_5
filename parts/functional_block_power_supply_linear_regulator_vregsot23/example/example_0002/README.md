<!-- block-examples:start -->
# Linear regulator · VREG_SOT23-5 · Example 2

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_34505c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [128x64 Mono OLED PCB v2 · 34505c](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34505c&block=B4) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 34505c B4">](circuit.svg)

Diagram from 34505c · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 34505c | U2 · IN | Input bypass · C1 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34505c&block=B4) |
| 34505c | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34505c&block=B4) |

## Components

VREG_SOT23-5, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [34505c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_34505c`
<!-- block-examples:end -->
