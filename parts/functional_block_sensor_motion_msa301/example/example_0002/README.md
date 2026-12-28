<!-- block-examples:start -->
# Motion sensor · MSA301 · Example 2

[functional_block_sensor_motion_msa301](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_1823f8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Hallowing M4 · 1823f8](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1823f8&block=B10) | layout_001 | IC2, C30, C23 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1823f8 B10">](circuit.svg)

Diagram from 1823f8 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1823f8 | IC2 · VDD | Local bypass · C23 1uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1823f8&block=B10) |
| 1823f8 | IC2 · VDDIO | Local bypass · C30 10uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1823f8&block=B10) |

## Components

MSA301, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [1823f8 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_msa301_adafruit_adaf_1823f8`
<!-- block-examples:end -->
