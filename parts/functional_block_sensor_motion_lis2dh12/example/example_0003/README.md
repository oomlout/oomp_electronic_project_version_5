<!-- block-examples:start -->
# Motion sensor · LIS2DH12 · Example 3

[functional_block_sensor_motion_lis2dh12](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c7b93c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Machine Learning MM Carrier · c7b93c](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B8) | layout_001 | U4, C30, C31, C29 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c7b93c B8">](circuit.svg)

Diagram from c7b93c · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c7b93c | U4 · VDD | Local bypass · C29 1.0uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B8) |
| c7b93c | U4 · VDD | Local bypass · C30 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B8) |
| c7b93c | U4 · VDD | Local bypass · C31 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B8) |

## Components

LIS2DH12, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [c7b93c analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis2dh12_sparkfun_spar_c7b93c`
<!-- block-examples:end -->
