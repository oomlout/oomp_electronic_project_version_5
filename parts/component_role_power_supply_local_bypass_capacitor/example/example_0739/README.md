<!-- atlas-category:start -->
# Local bypass capacitor · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0739 · caf987

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/README.md) · [Board pattern](../../../board_pattern_display_controller_dvi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 1u | 1 → +1V1, 2 → GND | Recorded association with U1 at DVDD on +1V1 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0014/README.md) |
| C5 | 100n | 1 → +1V1, 2 → GND | Recorded association with U1 at DVDD on +1V1 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0014/README.md) |
| C8 | 100n | 1 → +1V1, 2 → GND | Recorded association with U1 at DVDD on +1V1 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
