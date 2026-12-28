<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 31

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e15d81

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Si471x PCB · e15d81](../../../oomp_project_github_adafruit_adafruit_si4713_pcb_adafruit_si471x_pcb_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e15d81&block=B4) | layout_001 | U2, C4, C5, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e15d81 B4">](circuit.svg)

Diagram from e15d81 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e15d81 | U2 · IN | Input bypass · C5 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e15d81&block=B4) |
| e15d81 | U2 · OUT | Output bypass · C1 22nF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e15d81&block=B4) |
| e15d81 | U2 · OUT | Output bypass · C4 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e15d81&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_22_nano_farad](https://oom.lt/electronic_capacitor_0805_22_nano_farad)

First listed board · [e15d81 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_si4713_pcb_adafruit_si471x_pcb_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_e15d81`
<!-- block-examples:end -->
