<!-- block-examples:start -->
# Switching converter · MPM3610 · Example 1

[functional_block_power_supply_switching_converter_buck_mpm3610](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2ba6f5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MPM3610 · 2ba6f5](../../../oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba6f5&block=B1) | layout_001 | IC1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2ba6f5 B1">](circuit.svg)

Diagram from 2ba6f5 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2ba6f5 | IC1 · IN | Input bypass · C2 22uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba6f5&block=B1) |
| 2ba6f5 | IC1 · OUT | Output bypass · C1 22uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba6f5&block=B1) |

## Components

MPM3610, [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [2ba6f5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_mpm3610_adafruit_adaf_2ba6f5`
<!-- block-examples:end -->
