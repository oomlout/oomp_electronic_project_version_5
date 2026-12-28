<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun open Scale

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0219 · 3bf145

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 1.0uF | 1 → 5V, 2 → GND | Inferred association with U4 at VCC on 5V | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0014/README.md) |
| C6 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U4 at AVCC on 5V | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0014/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VCC on 3.3V | [B8](../../../functional_block_sensor_environmental_tmp102/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U6 at VCC on 5V | [B29](../../../functional_block_communication_usb_uart_ft231/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
