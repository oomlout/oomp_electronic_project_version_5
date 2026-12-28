<!-- atlas-category:start -->
# Local bypass capacitor · ESP32 S2 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0089 · 16a614

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 4.7uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDD on 3.3V | [B29](../../../functional_block_communication_usb_uart_cp2102/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
