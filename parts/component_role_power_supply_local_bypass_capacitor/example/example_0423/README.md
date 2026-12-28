<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Blynk Board ESP8266

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0423 · 73e883

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U2 at VDDA on VCC | [B7](../../../functional_block_controller_microcontroller_esp8266/example/example_0003/README.md) |
| C18 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U6 at VDD on VCC | [B9](../../../functional_block_sensor_environmental_si7021/example/example_0004/README.md) |
| C16 | 0.1uF | 1 → 3.3V_F, 2 → GND | Inferred association with U4 at VCCIO on 3.3V_F | [B37](../../../functional_block_communication_usb_uart_ft231/example/example_0007/README.md) |
| C17 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U5 at VCC on VCC | [B59](../../../functional_block_memory_flash/example/example_0048/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
