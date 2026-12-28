<!-- atlas-category:start -->
# Local bypass capacitor · Adafrruit PCF8523 QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0562 · 9af218

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafrruit_pcf8523_qt_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafrruit_pcf8523_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B3](../../../functional_block_clock_realtime_pcf8523/example/example_0006/README.md) |
| C4 | 10uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B3](../../../functional_block_clock_realtime_pcf8523/example/example_0006/README.md) |
| C5 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B3](../../../functional_block_clock_realtime_pcf8523/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
