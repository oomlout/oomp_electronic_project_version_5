<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Micro Mod ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0078 · 14e1bf

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 100pF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0039/README.md) |
| C21 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0039/README.md) |
| C22 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0039/README.md) |
| C25 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0039/README.md) |
| C23 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B19](../../../functional_block_communication_usb_uart_cp210x/example/example_0003/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B19](../../../functional_block_communication_usb_uart_cp210x/example/example_0003/README.md) |
| C7 | 4.7uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B19](../../../functional_block_communication_usb_uart_cp210x/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
