<!-- block-examples:start -->
# Microcontroller · ATSAMD21G-A · Example 10

[functional_block_controller_microcontroller_atsamd21ga](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e43454

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [sparkfun 9dof razor imu · e43454](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454&block=B7) | layout_001 | U4, C11 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e43454 B7">](circuit.svg)

Diagram from e43454 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e43454 | U4 · VDDIO | Local bypass · C11 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454&block=B7) |
| e43454 | U4 · VDDIO | Local bypass · C7 0.1uF · 3.3V to GND (inferred, 2.75 mm) | [B26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454&block=B26) |

## Components

ATSAMD21G-A, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [e43454 analysis](../../../../parts/oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atsamd21ga_sparkfun_spar_e43454`
<!-- block-examples:end -->
