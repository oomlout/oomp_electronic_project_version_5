<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 28

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_dc82e3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafuit 9 DOF · dc82e3](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_9_dof_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc82e3&block=B3) | layout_001 | U4, C8, C9 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dc82e3 B3">](circuit.svg)

Diagram from dc82e3 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dc82e3 | U4 · IN | Input bypass · C9 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc82e3&block=B3) |
| dc82e3 | U4 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc82e3&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [dc82e3 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_dc82e3`
<!-- block-examples:end -->
