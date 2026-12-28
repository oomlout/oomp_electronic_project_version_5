<!-- atlas-category:start -->
# Local bypass capacitor · RP2040 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0149 · 27c9b5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |
| C18 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |
| C20 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |
| C22 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |
| C23 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |
| C27 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VDD on 3.3V | [B36](../../../functional_block_lighting_addressable_ws2812/example/example_0001/README.md) |
| C4 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B37](../../../functional_block_memory_flash/example/example_0047/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
