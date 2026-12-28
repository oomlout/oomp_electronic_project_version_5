<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Azure Wave Module Thing Plus AW CU488

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0056 · 113898

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_thing_plus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDD on 3.3V | [B25](../../../functional_block_communication_usb_uart_cp2102/example/example_0007/README.md) |
| C3 | 4.7uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDD on 3.3V | [B25](../../../functional_block_communication_usb_uart_cp2102/example/example_0007/README.md) |
| C4 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B5](../../../functional_block_controller_module_aw_cu488/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
