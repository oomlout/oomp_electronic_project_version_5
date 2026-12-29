<!-- atlas-category:start -->
# LED current-limiting resistor · reCamera S101 OV5647 v1.1

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0837 · 0151a1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R34 | 1K | 1 → Net-(D5-+), 2 → VIN | Only D5 and R34 share Net-(D5-+) | [B10](../../../functional_block_indicator_status/example/example_0429/README.md) |
| R29 | 1K | 1 → Net-(D6-+), 2 → VIN | Only D6 and R29 share Net-(D6-+) | [B10](../../../functional_block_indicator_status/example/example_0429/README.md) |
| R33 | 1K | 1 → Net-(D7-+), 2 → VIN | Only D7 and R33 share Net-(D7-+) | [B10](../../../functional_block_indicator_status/example/example_0429/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
