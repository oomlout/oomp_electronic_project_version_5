<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Matrix Portal M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0607 · a7e35e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | .1u | 1 → GND, 2 → 3.3V | Inferred association with U3 at VCC on 3.3V | [B33](../../../functional_block_memory_flash/example/example_0025/README.md) |
| C5 | 0.1uF | 1 → GND, 2 → +5V | Inferred association with U5 at VCC on +5V | [B31](../../../functional_block_level_translation_integrated/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
