<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Data Logger Io T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0123 · 1fc599

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B32](../../../functional_block_communication_usb_uart_ch340/example/example_0032/README.md) |
| C12 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B32](../../../functional_block_communication_usb_uart_ch340/example/example_0032/README.md) |
| C17 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B30](../../../functional_block_analog_switch/example/example_0008/README.md) |
| C18 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B30](../../../functional_block_analog_switch/example/example_0008/README.md) |
| C3 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B29](../../../functional_block_analog_switch/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
