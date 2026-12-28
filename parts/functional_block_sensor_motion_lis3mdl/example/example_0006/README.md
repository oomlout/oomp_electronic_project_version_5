<!-- block-examples:start -->
# Motion sensor · LIS3MDL · Example 6

[functional_block_sensor_motion_lis3mdl](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e84a77

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LIS3 MDL · e84a77](../../../oomp_project_github_adafruit_adafruit_lis3_mdl_pcb_adafruit_lis3_mdl_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e84a77&block=B6) | layout_001 | IC1, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e84a77 B6">](circuit.svg)

Diagram from e84a77 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e84a77 | IC1 · VDDIO | Local bypass · C1 0.1uF · 3.3V to GND (inferred, 1.41 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e84a77&block=B13) |
| e84a77 | IC1 · VDDIO | Local bypass · C5 1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e84a77&block=B6) |

## Components

LIS3MDL, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [e84a77 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lis3_mdl_pcb_adafruit_lis3_mdl_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis3mdl_adafruit_adaf_e84a77`
<!-- block-examples:end -->
