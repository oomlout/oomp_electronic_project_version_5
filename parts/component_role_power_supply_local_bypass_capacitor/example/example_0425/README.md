<!-- atlas-category:start -->
# Local bypass capacitor · SMT Datalogger Shield Rev C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0425 · 74b4f3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → Net-(IC1-VDD), 2 → GND | Recorded association with IC1 at VDD on Net-(IC1-VDD) | [B1](../../../functional_block_clock_realtime_pcf8523/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
