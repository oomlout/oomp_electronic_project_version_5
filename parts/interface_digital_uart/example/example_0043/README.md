<!-- atlas-category:start -->
# UART · Spark Fun Micro Mod ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0043 · 14e1bf

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 17 → 17-G3/TX1/AUD_OUT, 19 → 16-G4/RX1/AUD_IN, 46 → 17-G3/TX1/AUD_OUT, 48 → 16-G4/RX1/AUD_IN, 54 → 16-G4/RX1/AUD_IN, 56 → 17-G3/TX1/AUD_OUT | Signal names on the same connector | [B20](../../../functional_block_connector_card_edge_micromod/example/example_0002/README.md) |
| U2 | ESP32 | 25 → 16-G4/RX1/AUD_IN, 27 → 17-G3/TX1/AUD_OUT | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0039/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Micro Mod ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
