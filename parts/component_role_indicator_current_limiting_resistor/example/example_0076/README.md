<!-- atlas-category:start -->
# LED current-limiting resistor · Lumi Drive

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0076 · 16af89

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → Net-(D2-PadA), 2 → V_USB | Only D2 and R2 share Net-(D2-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0401/README.md) |
| R1 | 1k | 1 → GND, 2 → Net-(D9-PadC) | Only D9 and R1 share Net-(D9-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0400/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
