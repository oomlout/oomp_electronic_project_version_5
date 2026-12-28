<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Circuit Playground Bluefruit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0506 · 8d11ce

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C21 | 0.1uF X7R 10% | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B9](../../../functional_block_controller_microcontroller_nrf52840/example/example_0001/README.md) |
| C23 | 10uF X5R | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B9](../../../functional_block_controller_microcontroller_nrf52840/example/example_0001/README.md) |
| C24 | 1uF X7R 10% | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B9](../../../functional_block_controller_microcontroller_nrf52840/example/example_0001/README.md) |
| C18 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with IC4 at VDD on 3.3V | [B11](../../../functional_block_sensor_motion_lis3dh/example/example_0007/README.md) |
| C20 | 0.1uF X7R 10% | 1 → GND, 2 → 3.3V | Inferred association with IC3 at VCC on 3.3V | [B55](../../../functional_block_memory_flash/example/example_0030/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
