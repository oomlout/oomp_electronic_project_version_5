<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Feather RP2040 USB Host

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0131 · 358d68

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C21 | 22uF | 1 → VHI, 2 → GND | Recorded association with IC2 at VIN on VHI | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |
| C27 | 0.1uF | 1 → GND, 2 → VHI | Recorded association with IC2 at VIN on VHI | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |
| C28 | 10uF/16V | 1 → VHI, 2 → GND | Recorded association with IC2 at VIN on VHI | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
