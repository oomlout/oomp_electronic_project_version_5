<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGEUDFN-8 · Example 71

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_58bfda

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Weather Carrier · 58bfda](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B6) | layout_001 | U5, C1, C13, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 58bfda B6">](circuit.svg)

Diagram from 58bfda · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 58bfda | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B6) |
| 58bfda | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B6) |
| 58bfda | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B6) |

## Components

AP7361C-33FGEUDFN-8, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), 10uF

First listed board · [58bfda analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_58bfda`
<!-- block-examples:end -->
