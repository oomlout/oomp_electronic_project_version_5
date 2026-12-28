<!-- pattern-examples:start -->
# Spark Fun MP3 Shield · example_0019

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4eaf0d)

[<img src="../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4eaf0d modules">](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/README.md#inside-the-board)

Source · sparkfun · 4eaf0d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Q1 · 12.288MHz | [B1](../../../functional_block_clock_crystal/example/example_0104/README.md) |
| [Codec](../../../../navigation/functional_block/audio/codec/vs1053/README.md) | U3 · VS1053<br>Local bypass C15 (inferred) | [B2](../../../functional_block_audio_codec_vs1053/example/example_0004/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Output filter](../../../../navigation/functional_block/audio/output_filter/README.md) | AC Coupling L · AC Coupling R | [B3](../../../functional_block_audio_output_filter/example/example_0029/README.md), [B4](../../../functional_block_audio_output_filter/example/example_0030/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Power | [B5](../../../functional_block_indicator_status_power/example/example_0214/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) | U1 · 3.3V<br>Output bypass C5 | [B6](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) | U4 · 1.8V<br>Input bypass C6 · Output bypass C1 · Output bypass C2 | [B7](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 470pF | [B8](../../../functional_block_analog_capacitor/example/example_1041/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 100k | [B9](../../../functional_block_analog_rail_bias/example/example_1248/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1249/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1250/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1251/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1252/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K | [B14](../../../functional_block_analog_resistor/example/example_0716/README.md), [B15](../../../functional_block_analog_resistor/example/example_0717/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × NC · AC Coupling Gnd | [B16](../../../functional_block_configuration_strap/example/example_0652/README.md), [B17](../../../functional_block_configuration_strap/example/example_0653/README.md), [B18](../../../functional_block_configuration_strap/example/example_0654/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U2 · 32 pads · 2.54 mm | [B19](../../../functional_block_connector_arduino/example/example_0038/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | JP1 · AUDIO-JACKSMD2 | [B20](../../../functional_block_connector_audio/example/example_0037/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | J1 · 2 × 3 · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1818/README.md) |
| [Audio extension header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP3 · 3 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1819/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U7 · 74HC4050 LVL CONVERTER | [B23](../../../functional_block_level_translation_integrated_74hc4050/example/example_0036/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | U6 · USD-SOCKET | [B24](../../../functional_block_memory_removable/example/example_0072/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF | [B25](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [1.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 0.1uF | [B28](../../../functional_block_power_supply_bypass/example/example_1076/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · Reset | [B30](../../../functional_block_programming_reset/example/example_0172/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINT3X5 | [B31](../../../functional_block_test_contact/example/example_0689/README.md), [B32](../../../functional_block_test_contact/example/example_0586/README.md) |
<!-- pattern-examples:end -->
