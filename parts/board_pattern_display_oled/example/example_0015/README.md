<!-- pattern-examples:start -->
# 1.81 Grayscale OLED Breakout · example_0015

[board_pattern_display_oled](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558)

[<img src="../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a1c558 modules">](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/README.md#inside-the-board)

Source · sparkfun · a1c558 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/README.md) | U1 · AP3012<br>Input bypass C1 (inferred) | [B1](../../../functional_block_power_supply_switching_converter_boost/example/example_0014/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_1243/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/oled/README.md) | DS1 · OEL_1.8OEL_Y3B | [B2](../../../functional_block_display_panel_oled/example/example_0027/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C8 · Output bypass C9 | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0087/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C7 · 2.2uF/25V | [B4](../../../functional_block_analog_capacitor/example/example_1425/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_2454/README.md) |
| [Txb0104](../../../../navigation/functional_block/level_translation/integrated/txb0104/README.md) | U3 · TXB0104 | [B6](../../../functional_block_level_translation_integrated_txb0104/example/example_0007/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 1.0uF | [B7](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_1190/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C11 · 0.1uF | [B8](../../../functional_block_power_supply_bypass/example/example_1242/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 7 × TEST-POINT3 | [B11](../../../functional_block_test_contact/example/example_0879/README.md), [B12](../../../functional_block_test_contact/example/example_0880/README.md), [B13](../../../functional_block_test_contact/example/example_0881/README.md), [B14](../../../functional_block_test_contact/example/example_0882/README.md), [B15](../../../functional_block_test_contact/example/example_0883/README.md), [B16](../../../functional_block_test_contact/example/example_1117/README.md), [B17](../../../functional_block_test_contact/example/example_0884/README.md) |
<!-- pattern-examples:end -->
