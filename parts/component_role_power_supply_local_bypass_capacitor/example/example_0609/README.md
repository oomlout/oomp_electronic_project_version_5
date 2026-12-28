<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Power Boost 500 Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0609 · a88429

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VBAT, 2 → GND | Recorded association with U1 at VBAT on VBAT | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → VBAT, 2 → GND | Recorded association with U1 at VBAT on VBAT | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
