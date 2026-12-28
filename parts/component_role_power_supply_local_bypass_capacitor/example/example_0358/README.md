<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun IoT RedBoard - ESP32-P4 (PoE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0358 · 61f093

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C32 | 1.0uF | 1 → VDD_FLASH, 2 → GND | Inferred association with U4 at VCC on VDD_FLASH | [B82](../../../functional_block_memory_flash/example/example_0040/README.md) |
| C51 | 0.1uF | 1 → VDD_FLASH, 2 → GND | Inferred association with U4 at VCC on VDD_FLASH | [B82](../../../functional_block_memory_flash/example/example_0040/README.md) |
| C57 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VDDIO on 3.3V | [B64](../../../functional_block_communication_ethernet/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
