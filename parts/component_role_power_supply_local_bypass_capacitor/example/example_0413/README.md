<!-- atlas-category:start -->
# Local bypass capacitor · Tiny Reflow Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0413 · 72705e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_reflow/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 100nF | 1 → 3V3, 2 → GND | Inferred association with U1 at VCC on 3V3 | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0007/README.md) |
| C13 | 100nF | 1 → 3V3, 2 → GND | Inferred association with U4 at VCC on 3V3 | [B26](../../../functional_block_communication_usb_uart_ch340/example/example_0003/README.md) |
| C8 | 100nF | 1 → 3V3, 2 → GND | Inferred association with U3 at DVDD on 3V3 | [B1](../../../functional_block_sensor_thermocouple_max31856/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
