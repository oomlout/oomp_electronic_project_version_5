<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 157

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_fb2b56

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Dual Port Logging Shield · fb2b56](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb2b56&block=B7) | layout_001 | U1, C1, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fb2b56 B7">](circuit.svg)

Diagram from fb2b56 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fb2b56 | U1 · OUT | Output bypass · C1 0.1uF · VCC_1 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb2b56&block=B7) |
| fb2b56 | U1 · OUT | Output bypass · C7 2.2uF · VCC_1 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb2b56&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [fb2b56 analysis](../../../../parts/oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_fb2b56`
<!-- block-examples:end -->
