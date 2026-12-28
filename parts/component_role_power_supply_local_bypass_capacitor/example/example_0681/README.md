<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun Thing Plus - RP2350 (Ding and Dent)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0681 · b96645

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 0.1uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0005/README.md) |
| C19 | 0.1uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0005/README.md) |
| C20 | 10uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0005/README.md) |
| C7 | 0.1uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0005/README.md) |
| C10 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VDD on 3.3V | [B39](../../../functional_block_memory_flash/example/example_0056/README.md) |
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VDD on 3.3V | [B39](../../../functional_block_memory_flash/example/example_0056/README.md) |
| C25 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Inferred association with U7 at VCC on 3.3V_SW | [B38](../../../functional_block_lighting_addressable_led_ws2812/example/example_0093/README.md) |
| C26 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U11 at VDD on 3.3V | [B40](../../../functional_block_memory_psram/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
