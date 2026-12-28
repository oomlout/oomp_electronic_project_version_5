<!-- block-examples:start -->
# Microcontroller · ATTINY84-ARDUINO · Example 14

[functional_block_controller_microcontroller_attiny84](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f5e937

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Solid State Relay · f5e937](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B12) | [layout_001](layout_001/README.md) | U4 | proposed |
| [Qwiic Quad Relay · 449dd6](../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B9) | [layout_002](layout_002/README.md) | U4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f5e937 B12">](circuit.svg)

Diagram from f5e937 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f5e937 | U4 · VCC | Local bypass · C5 0.1uF · 3.3V to GND (inferred, 2.73 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B15) |
| 449dd6 | U4 · VCC | Local bypass · C5 0.1uF · 3.3V to GND (inferred, 1.77 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B17) |

## Components

ATTINY84-ARDUINO

First listed board · [f5e937 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_attiny84_sparkfun_spar_f5e937`
<!-- block-examples:end -->
