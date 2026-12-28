<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit DS3231 Pi RTC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0909 · fc2ba5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_rtc_ds3231_pcb_adafruit_ds3231_pi_rtc_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_rtc_ds3231_pcb_adafruit_ds3231_pi_rtc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with IC2 at VCC on 3.3V | [B1](../../../functional_block_clock_realtime_ds3231/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
