<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGEUDFN-8 · Example 1

[functional_block_power_supply_linear_regulator_ap7361c](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1452b7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MM Mikro BUS Carrier · 1452b7](../../../oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1452b7&block=B1) | layout_001 | U2, C9, C10, C11, MEAS0 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1452b7 B1">](circuit.svg)

Diagram from 1452b7 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1452b7 | U2 · IN | Input bypass · C13 0.22uF · VIN to GND (inferred, 2.06 mm) | [B24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1452b7&block=B24) |
| 1452b7 | U2 · OUT | Output bypass · C10 1.0uF · N$1 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1452b7&block=B1) |
| 1452b7 | U2 · OUT | Output bypass · C11 0.22uF · N$1 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1452b7&block=B1) |
| 1452b7 | U2 · OUT | Output bypass · C9 10uF · N$1 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1452b7&block=B1) |

## Components

AP7361C-33FGEUDFN-8, [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), JUMPER-COMBO_2_NC_TRACE

First listed board · [1452b7 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap7361c_sparkfun_spar_1452b7`
<!-- block-examples:end -->
