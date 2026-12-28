<!-- atlas-category:start -->
# Local bypass capacitor · Digital Sandbox

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0530 · 92e5e4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/README.md) · [Board pattern](../../../board_pattern_controller_education/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U2 at AVCC on VCC | [B11](../../../functional_block_controller_microcontroller_atmega328/example/example_0032/README.md) |
| C6 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U2 at VCC on VCC | [B11](../../../functional_block_controller_microcontroller_atmega328/example/example_0032/README.md) |
| C8 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U4 at VCC on VCC | [B14](../../../functional_block_sensor_temperature_mcp9700/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U5 at VCCIO on 5V | [B42](../../../functional_block_communication_usb_uart_ft232/example/example_0015/README.md) |
| C9 | 10uF | A → 5V, C → GND | Inferred association with U5 at VCC on 5V | [B42](../../../functional_block_communication_usb_uart_ft232/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
