<!-- block-examples:start -->
# Microcontroller · CY8C4245LQI-483 · Example 4

[functional_block_controller_microcontroller_cy8c4245](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d4099b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle LED Control Board · d4099b](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B5) | layout_001 | U1, C3, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d4099b B5">](circuit.svg)

Diagram from d4099b · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d4099b | U1 · VDDA | Local bypass · C2 1.0uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B5) |
| d4099b | U1 · VDDD | Local bypass · C3 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B5) |
| d4099b | U1 · VCCD | Local bypass · C4 0.1uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B5) |

## Components

CY8C4245LQI-483, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [d4099b analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_cy8c4245_sparkfun_spar_d4099b`
<!-- block-examples:end -->
