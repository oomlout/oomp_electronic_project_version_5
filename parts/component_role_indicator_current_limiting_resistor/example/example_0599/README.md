<!-- atlas-category:start -->
# LED current-limiting resistor · Little Wire ISP

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0599 · b6d224

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_little_wire_isp_little_wire_isp_current/README.md) · [Board pattern](../../../board_pattern_programmer_avr/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_little_wire_isp_little_wire_isp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 470R | 1 → 5.0V, 2 → N$9 | Only D4 and R4 share N$9 | [B2](../../../functional_block_indicator_status_power/example/example_0104/README.md) |
| R7 | 1K | 1 → 5.0V, 2 → N$3 | Only D5 and R7 share N$3 | [B3](../../../functional_block_indicator_activity/example/example_0268/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
