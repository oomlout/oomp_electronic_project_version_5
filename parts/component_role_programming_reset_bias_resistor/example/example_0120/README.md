<!-- atlas-category:start -->
# Reset bias resistor · Adafruit TIMESQUARE

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0120 · 573d45

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_timesquare_diy_watch_kit_adafruit_timesquare_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_matrix/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_timesquare_diy_watch_kit_adafruit_timesquare_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10K | 1 → VCC, 2 → Net-(IC2-PC6(/RESET/PCI14)) | Reset connected to VCC | [B3](../../../functional_block_programming_reset/example/example_0038/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
