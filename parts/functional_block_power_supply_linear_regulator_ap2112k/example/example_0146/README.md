<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 146

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e46747

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Audio Output Board · e46747](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B11) | layout_001 | U2, C1, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e46747 B11">](circuit.svg)

Diagram from e46747 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e46747 | U2 · IN | Input bypass · C5 2.2uF · VIN to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B11) |
| e46747 | U2 · IN | Input bypass · C6 0.1uF · VIN to GND (inferred, 3.42 mm) | [B50](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B50) |
| e46747 | U2 · OUT | Output bypass · C1 2.2uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B11) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [e46747 analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_e46747`
<!-- block-examples:end -->
