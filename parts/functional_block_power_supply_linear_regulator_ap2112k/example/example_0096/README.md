<!-- block-examples:start -->
# Linear regulator · 3.3V/600mA · Example 96

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_50ee58

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Pi SHIM · 50ee58](../../../oomp_project_github_sparkfun_qwiic_pi_shim_qwiic_pi_shim_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=50ee58&block=B2) | [layout_001](layout_001/README.md) | U2, C1, C3 | proposed |
| [Qwiic Shield for Raspberry Pi · 3e212d](../../../oomp_project_github_sparkfun_qwiic_hat_for_raspberry_pi_qwiic_shield_for_raspberry_pi_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B2) | [layout_002](layout_002/README.md) | U2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 50ee58 B2">](circuit.svg)

Diagram from 50ee58 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 50ee58 | U2 · IN | Input bypass · C1 1.0uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=50ee58&block=B2) |
| 50ee58 | U2 · OUT | Output bypass · C3 1.0uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=50ee58&block=B2) |
| 3e212d | U2 · IN | Input bypass · C1 1.0uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B2) |
| 3e212d | U2 · OUT | Output bypass · C3 1.0uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B2) |

## Components

3.3V/600mA, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [50ee58 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_pi_shim_qwiic_pi_shim_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_50ee58`
<!-- block-examples:end -->
