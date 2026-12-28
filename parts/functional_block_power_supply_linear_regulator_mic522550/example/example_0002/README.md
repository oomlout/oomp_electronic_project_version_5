<!-- block-examples:start -->
# Linear regulator · MIC5225-5.0v · Example 2

[functional_block_power_supply_linear_regulator_mic522550](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_673278

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Trinket 5 V · 673278](../../../oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=673278&block=B5) | [layout_001](layout_001/README.md) | IC2, C1 | proposed |
| [Adafruit Trinket 5 V micro USB · 29a3fd](../../../oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B5) | [layout_002](layout_002/README.md) | IC2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 673278 B5">](circuit.svg)

Diagram from 673278 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 673278 | IC2 · VIN | Input bypass · C1 10uF · VBAT to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=673278&block=B5) |
| 29a3fd | IC2 · VIN | Input bypass · C1 10uF · VBAT to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B5) |

## Components

MIC5225-5.0v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [673278 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522550_adafruit_adaf_673278`
<!-- block-examples:end -->
