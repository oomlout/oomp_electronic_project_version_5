<!-- atlas-category:start -->
# Local bypass capacitor · ESP8266 Thing Dev 4 H

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0864 · f32cdc

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U2 at VDDA on VCC | [B6](../../../functional_block_controller_microcontroller_esp8266/example/example_0006/README.md) |
| C10 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U3 at VCC on VCC | [B39](../../../functional_block_memory_flash/example/example_0065/README.md) |
| C14 | 0.1uF | 1 → 3.3V_F, 2 → GND | Inferred association with U4 at VCCIO on 3.3V_F | [B27](../../../functional_block_communication_usb_uart/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
