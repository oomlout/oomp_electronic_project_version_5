<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Feather RP2040 Think Ink

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0790 · dc3a29

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_think_ink_adafruit_feather_rp2040_think_ink_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_think_ink_adafruit_feather_rp2040_think_ink_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0015/README.md) |
| C6 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0015/README.md) |
| C7 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0015/README.md) |
| C8 | 1uF/25V | 1 → 1.2V, 2 → GND | Recorded association with IC1 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0015/README.md) |
| C20 | 10uF/16V | 1 → VBAT, 2 → GND | Inferred association with U3 at VBAT on VBAT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
