<!-- block-examples:start -->
# Linear regulator · AP2127K-1.8V · Example 33

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c7b93c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Machine Learning MM Carrier · c7b93c](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B7) | layout_001 | U3, C23, C22 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c7b93c B7">](circuit.svg)

Diagram from c7b93c · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c7b93c | U3 · IN | Input bypass · C22 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B7) |
| c7b93c | U3 · OUT | Output bypass · C23 0.1uF · 1.8V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B7) |

## Components

AP2127K-1.8V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [c7b93c analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_sparkfun_spar_c7b93c`
<!-- block-examples:end -->
