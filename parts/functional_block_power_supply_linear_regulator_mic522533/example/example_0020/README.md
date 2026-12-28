<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3v · Example 20

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a4d0c8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Trinket 3 V micro USB · a4d0c8](../../../oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_3_v_micro_usb_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a4d0c8&block=B6) | [layout_001](layout_001/README.md) | IC2, C1 | proposed |
| [Adafruit Trinket 3.3 V · ca1156](../../../oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_3_3_v_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca1156&block=B6) | [layout_002](layout_002/README.md) | IC2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a4d0c8 B6">](circuit.svg)

Diagram from a4d0c8 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a4d0c8 | IC2 · VIN | Input bypass · C1 10uF · Net-(IC2-EN) to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a4d0c8&block=B6) |
| ca1156 | IC2 · VIN | Input bypass · C1 10uF · Net-(IC2-EN) to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca1156&block=B6) |

## Components

MIC5225-3.3v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a4d0c8 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_3_v_micro_usb_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_a4d0c8`
<!-- block-examples:end -->
