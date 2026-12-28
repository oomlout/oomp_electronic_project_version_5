<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 27

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_cc8a6e_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafuit 10 DOF · cc8a6e](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B3) | layout_001 | U4, C8, C9 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cc8a6e B3">](circuit.svg)

Diagram from cc8a6e · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cc8a6e | U4 · IN | Input bypass · C9 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B3) |
| cc8a6e | U4 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [cc8a6e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_cc8a6e_b3`
<!-- block-examples:end -->
