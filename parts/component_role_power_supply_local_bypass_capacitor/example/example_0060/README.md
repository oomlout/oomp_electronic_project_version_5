<!-- atlas-category:start -->
# Local bypass capacitor · Minimal P4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0060 · 12377b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C30 | 1uF | 1 → /VDD_FLASH, 2 → GND | Recorded association with U3 at VCC on /VDD_FLASH | [B27](../../../functional_block_memory_flash/example/example_0002/README.md) |
| C31 | 0.1uF | 1 → /VDD_FLASH, 2 → GND | Recorded association with U3 at VCC on /VDD_FLASH | [B27](../../../functional_block_memory_flash/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
