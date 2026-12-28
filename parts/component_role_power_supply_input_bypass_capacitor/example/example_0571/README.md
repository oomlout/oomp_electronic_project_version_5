<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit USB Host Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0571 · fa5936

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VIN, 2 → GND | Recorded association with IC1 at VIN on VIN | [B3](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0005/README.md) |
| C5 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with IC1 at VIN on VIN | [B3](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0005/README.md) |
| C6 | 22uF | 1 → VIN, 2 → GND | Recorded association with IC1 at VIN on VIN | [B3](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0005/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
