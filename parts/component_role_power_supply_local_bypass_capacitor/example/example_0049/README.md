<!-- atlas-category:start -->
# Local bypass capacitor · ESP32 Thing Plus UFL

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0049 · 0fbcce

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B18](../../../functional_block_communication_usb_uart_cp2102/example/example_0006/README.md) |
| C3 | 4.7uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B18](../../../functional_block_communication_usb_uart_cp2102/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
