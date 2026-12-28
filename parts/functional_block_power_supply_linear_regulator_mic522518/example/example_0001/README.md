<!-- block-examples:start -->
# Linear regulator · MIC5225-1.8V · Example 1

[functional_block_power_supply_linear_regulator_mic522518](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_bc601f_b6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ICM20948 · bc601f](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B6) | layout_001 | U1, C5, C6 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bc601f B6">](circuit.svg)

Diagram from bc601f · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bc601f | U1 · IN | Input bypass · C5 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B6) |
| bc601f | U1 · OUT | Output bypass · C6 10uF · 1.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B6) |
| bc601f | U1 · OUT | Output bypass · C7 0.1uF · 1.8V to GND (inferred, 3.26 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B14) |

## Components

MIC5225-1.8V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [bc601f analysis](../../../../parts/oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522518_adafruit_adaf_bc601f_b6`
<!-- block-examples:end -->
