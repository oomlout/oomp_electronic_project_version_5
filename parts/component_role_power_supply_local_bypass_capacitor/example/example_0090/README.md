<!-- atlas-category:start -->
# Local bypass capacitor · Lumi Drive

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0090 · 16af89

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B9](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B9](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0001/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B21](../../../functional_block_memory_flash/example/example_0045/README.md) |
| C1 | 4.7uF | 1 → V_BATT, 2 → GND | Inferred association with U1 at VBAT on V_BATT | [B3](../../../functional_block_battery_charger_mcp73831/example/example_0038/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
