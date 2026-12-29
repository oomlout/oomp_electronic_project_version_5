<!-- atlas-category:start -->
# Local bypass capacitor · Red Bot

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0389 · 6b5ee6

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VCC on 5V | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0027/README.md) |
| C3 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at AVCC on 5V | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0027/README.md) |
| C4 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at VCC on 5V | [B6](../../../functional_block_drive_motor_tb6612/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
