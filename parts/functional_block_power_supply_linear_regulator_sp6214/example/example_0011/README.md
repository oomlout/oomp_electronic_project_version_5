<!-- block-examples:start -->
# Linear regulator · 1.8V/100mA · Example 11

[functional_block_power_supply_linear_regulator_sp6214](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_fef171

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Gator Particle · fef171](../../../oomp_project_github_sparkfun_gator_particle_gator_particle_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B5) | layout_001 | U1, C1, C3, C5, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fef171 B5">](circuit.svg)

Diagram from fef171 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fef171 | U1 · IN | Input bypass · C1 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B5) |
| fef171 | U1 · IN | Input bypass · C5 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B5) |
| fef171 | U1 · OUT | Output bypass · C3 0.1uF · 1.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B5) |
| fef171 | U1 · OUT | Output bypass · C4 4.7uF · 1.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B5) |

## Components

1.8V/100mA, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [fef171 analysis](../../../../parts/oomp_project_github_sparkfun_gator_particle_gator_particle_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sp6214_sparkfun_spar_fef171`
<!-- block-examples:end -->
