<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Feather RP2040 USB Host

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0134 · 358d68

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 22uF | 1 → 5.0V, 2 → GND | Recorded association with IC2 at VOUT on 5.0V | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |
| C22 | 22uF | 1 → 5.0V, 2 → GND | Recorded association with IC2 at VOUT on 5.0V | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |
| C26 | 0.1uF | 1 → GND, 2 → 5.0V | Recorded association with IC2 at VOUT on 5.0V | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |
| C15 | 1uF/25V | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B13](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |
| C4 | 10uF/16V | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B13](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
