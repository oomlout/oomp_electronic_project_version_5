<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit BQ24074

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0040 · 0edc6b

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 10K | 1 → ~{PGOOD}, 2 → Net-(D1-PadC) | Only D1 and R11 share Net-(D1-PadC) | [B6](../../../functional_block_indicator_status_power_good/example/example_0002/README.md) |
| R7 | 10K | 1 → ~{CHG}, 2 → Net-(D3-PadC) | Only D3 and R7 share Net-(D3-PadC) | [B7](../../../functional_block_indicator_status_charge/example/example_0003/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
