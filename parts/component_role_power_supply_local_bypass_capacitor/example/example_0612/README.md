<!-- atlas-category:start -->
# Local bypass capacitor · Lily Pad USB Plus Standalone

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0612 · a8c1f3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U5 at VCC on 3.3V | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0012/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U5 at VCC on 3.3V | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0012/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U5 at AVCC on 3.3V | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0012/README.md) |
| C5 | 1.0uF | 1 → GND, 2 → 3.3V | Recorded association with U5 at AVCC on 3.3V | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
