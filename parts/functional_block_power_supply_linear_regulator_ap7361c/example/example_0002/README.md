<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGEUDFN-8 · Example 2

[functional_block_power_supply_linear_regulator_ap7361c](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_336e10

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MM Qwiic Carrier Double · 336e10](../../../oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) | layout_001 | U5, C1, C2, C13, C9, C10, C11 | proposed |
| [MM Qwiic Carrier Single · 1ca519](../../../oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_single_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) | layout_001 | U5, C1, C2, C13, C9, C10, C11 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 336e10 B4">](circuit.svg)

Diagram from 336e10 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 336e10 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) |
| 336e10 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) |
| 336e10 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) |
| 336e10 | U5 · OUT | Output bypass · C10 1.0uF · N$1 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) |
| 336e10 | U5 · OUT | Output bypass · C11 0.22uF · N$1 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) |
| 336e10 | U5 · OUT | Output bypass · C9 10uF · N$1 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B4) |
| 1ca519 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) |
| 1ca519 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) |
| 1ca519 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) |
| 1ca519 | U5 · OUT | Output bypass · C10 1.0uF · N$1 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) |
| 1ca519 | U5 · OUT | Output bypass · C11 0.22uF · N$1 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) |
| 1ca519 | U5 · OUT | Output bypass · C9 10uF · N$1 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4) |

## Components

AP7361C-33FGEUDFN-8, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad)

First listed board · [336e10 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap7361c_sparkfun_spar_336e10`
<!-- block-examples:end -->
