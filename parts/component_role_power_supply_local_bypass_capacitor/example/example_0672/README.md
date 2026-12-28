<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun ESP8266 Thinga

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0672 · b75af0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDDA on VCC | [B7](../../../functional_block_controller_microcontroller_esp8266/example/example_0004/README.md) |
| C10 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U3 at VCC on VCC | [B35](../../../functional_block_memory_flash/example/example_0043/README.md) |
| C11 | DNP | 1 → VCC, 2 → GND | Inferred association with U7 at VDD on VCC | [B10](../../../functional_block_sensor_optical_tsl2561/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
