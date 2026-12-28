<!-- atlas-category:start -->
# I²C · Spark Fun Micro Mod ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0096 · 14e1bf

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 42 → 25-G1/AUD_LRCLK/SCL1, 44 → 26-G2/AUD_BCLK/SDA1, 50 → 26-G2/AUD_BCLK/SDA1, 51 → 26-G2/AUD_BCLK/SDA1, 52 → 25-G1/AUD_LRCLK/SCL1, 53 → 25-G1/AUD_LRCLK/SCL1 | Signal names on the same connector | [B20](../../../functional_block_connector_card_edge_micromod/example/example_0002/README.md) |
| U2 | ESP32 | 14 → 25-G1/AUD_LRCLK/SCL1, 15 → 26-G2/AUD_BCLK/SDA1 | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0039/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Micro Mod ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
