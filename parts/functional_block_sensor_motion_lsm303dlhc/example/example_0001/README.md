<!-- block-examples:start -->
# Motion sensor · LSM303DLHC · Example 1

[functional_block_sensor_motion_lsm303dlhc](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_08dc25

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Flora LSM303 · 08dc25](../../../oomp_project_github_adafruit_adafruit_flora_lsm303_pcb_adafruit_flora_lsm303_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=08dc25&block=B3) | layout_001 | U1, C3, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 08dc25 B3">](circuit.svg)

Diagram from 08dc25 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 08dc25 | U1 · VDD | Local bypass · C2 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=08dc25&block=B3) |
| 08dc25 | U1 · VDDIO | Local bypass · C3 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=08dc25&block=B3) |

## Components

LSM303DLHC, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [08dc25 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_flora_lsm303_pcb_adafruit_flora_lsm303_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm303dlhc_adafruit_adaf_08dc25`
<!-- block-examples:end -->
