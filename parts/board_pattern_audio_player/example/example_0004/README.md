<!-- pattern-examples:start -->
# Spark Fun Lil Soundie Audio Player · example_0004

[board_pattern_audio_player](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bbca2)

[<img src="../../../oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4bbca2 modules">](../../../oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/README.md#inside-the-board)

Source · sparkfun · 4bbca2 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Decoder](../../../../navigation/functional_block/audio/decoder/vs1000/README.md) | U2 · VS1000D<br>Local bypass C6 (inferred) | [B1](../../../functional_block_audio_decoder_vs1000/example/example_0002/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1070/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/spi/README.md) | U3 · 4MB Flash<br>Local bypass C12 (inferred) | [B2](../../../functional_block_memory_flash_spi/example/example_0006/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_1067/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz | [B3](../../../functional_block_clock_crystal/example/example_0103/README.md) |
| [Output filter](../../../../navigation/functional_block/audio/output_filter/README.md) | 2 × 470 | [B4](../../../functional_block_audio_output_filter/example/example_0027/README.md), [B5](../../../functional_block_audio_output_filter/example/example_0028/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D3 · RED | [B6](../../../functional_block_indicator_activity/example/example_0526/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 1.0uF | [B7](../../../functional_block_analog_capacitor/example/example_1036/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1037/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1A/23V/620mV | [B9](../../../functional_block_analog_diode/example/example_0410/README.md), [B10](../../../functional_block_analog_diode/example/example_0411/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10 × 100k · 3 × 1M + 1 more | [B11](../../../functional_block_analog_rail_bias/example/example_1232/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1233/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1234/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1235/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1236/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1237/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1238/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1239/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1240/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1241/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1242/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1243/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1244/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1245/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | J1 · Audio Jack | [B25](../../../functional_block_connector_audio/example/example_0036/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J4 · 6 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1794/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J3 · 8 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_1795/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J2 · AMP FCI 10103594-0001LF | [B28](../../../functional_block_connector_usb/example/example_0248/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH-MOMENTARY-2SMD | [B29](../../../functional_block_input_switch/example/example_0517/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B31](../../../functional_block_power_supply_bypass/example/example_1068/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1069/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1073/README.md) |
| [DVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B34](../../../functional_block_power_supply_bypass/example/example_1071/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1072/README.md) |
| [Esd](../../../../navigation/functional_block/protection/esd/README.md) | D4 · PESD1CAN | [B37](../../../functional_block_protection_esd/example/example_0017/README.md) |
<!-- pattern-examples:end -->
