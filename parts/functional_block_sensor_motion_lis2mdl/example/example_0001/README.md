<!-- block-examples:start -->
# Motion sensor · LIS2MDL · Example 1

[functional_block_sensor_motion_lis2mdl](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_cce162

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LIS2 MDL · cce162](../../../oomp_project_github_adafruit_adafruit_lis2_mdl_pcb_adafruit_lis2_mdl_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cce162&block=B6) | layout_001 | IC1, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cce162 B6">](circuit.svg)

Diagram from cce162 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cce162 | IC1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.45 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cce162&block=B11) |
| cce162 | IC1 · VDDIO | Local bypass · C5 1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cce162&block=B6) |

## Components

LIS2MDL, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [cce162 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lis2_mdl_pcb_adafruit_lis2_mdl_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis2mdl_adafruit_adaf_cce162`
<!-- block-examples:end -->
