<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit RP2040 CAN Bus Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0005 · 02a790

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0001/README.md) |
| C6 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0001/README.md) |
| C8 | 1uF/25V | 1 → 1.2V, 2 → GND | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0001/README.md) |
| C16 | 10uF/16V | 1 → 5.0V, 2 → GND | Inferred association with IC4 at VDDA on 5.0V | [B33](../../../functional_block_communication_can_controller/example/example_0001/README.md) |
| C26 | 0.1uF | 1 → GND, 2 → 5.0V | Inferred association with IC4 at VDDA on 5.0V | [B33](../../../functional_block_communication_can_controller/example/example_0001/README.md) |
| C27 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with IC4 at VDD on +3V3 | [B33](../../../functional_block_communication_can_controller/example/example_0001/README.md) |
| C28 | 10uF/16V | 1 → +3V3, 2 → GND | Inferred association with IC4 at VIO on +3V3 | [B33](../../../functional_block_communication_can_controller/example/example_0001/README.md) |
| C20 | 10uF/16V | 1 → VBAT, 2 → GND | Inferred association with U3 at VBAT on VBAT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
