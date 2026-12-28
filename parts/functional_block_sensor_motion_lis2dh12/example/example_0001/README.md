<!-- block-examples:start -->
# Motion sensor · LIS2DH12 · Example 1

[functional_block_sensor_motion_lis2dh12](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a081ce

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Artemis Dev Kit · a081ce](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce&block=B13) | layout_001 | U3, C16, C17 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a081ce B13">](circuit.svg)

Diagram from a081ce · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a081ce | U3 · VDD | Local bypass · C16 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce&block=B13) |
| a081ce | U3 · VDD | Local bypass · C17 10uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce&block=B13) |

## Components

LIS2DH12, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [a081ce analysis](../../../../parts/oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis2dh12_sparkfun_spar_a081ce`
<!-- block-examples:end -->
