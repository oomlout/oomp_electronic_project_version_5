<!-- atlas-category:start -->
# Reset bias resistor · MI0283QT_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0376 · 61900a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/README.md) · [Board pattern](../../../board_pattern_display_tft/example/example_0045/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 100k | 1 → A-LCD_RST, 2 → +3V3 | Reset connected to +3V3 | [B3](../../../functional_block_interface_buffer/example/example_0001/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
