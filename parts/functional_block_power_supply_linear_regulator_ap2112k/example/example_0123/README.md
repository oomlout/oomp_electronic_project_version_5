<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 123

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a476ca

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [RP2040 Mikro BUS · a476ca](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a476ca&block=B8) | [layout_001](layout_001/README.md) | U7, C9 | proposed |
| [RP2040 Thing Plus · 27c9b5](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27c9b5&block=B8) | [layout_002](layout_002/README.md) | U7, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a476ca B8">](circuit.svg)

Diagram from a476ca · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a476ca | U7 · OUT | Output bypass · C9 2.2uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a476ca&block=B8) |
| 27c9b5 | U7 · OUT | Output bypass · C9 2.2uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27c9b5&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [a476ca analysis](../../../../parts/oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_a476ca`
<!-- block-examples:end -->
