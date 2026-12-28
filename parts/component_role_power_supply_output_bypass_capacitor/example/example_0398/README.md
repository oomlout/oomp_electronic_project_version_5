<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit RA8875 TFT Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0398 · a7745b

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ra8875_breakout_board_pcb_adafruit_ra8875_tft_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ra8875_breakout_board_pcb_adafruit_ra8875_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 10uF | 1 → +3V3, 2 → GND | Recorded association with U4 at OUT on +3V3 | [B9](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0019/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
