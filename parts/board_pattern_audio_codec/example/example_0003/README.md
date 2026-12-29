<!-- pattern-examples:start -->
# Stereo Audio Codec Breakout WM8960 · example_0003

[board_pattern_audio_codec](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e04fb)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1e04fb modules">](../../../oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/README.md#inside-the-board)

Source · sparkfun · 1e04fb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Codec](../../../../navigation/functional_block/audio/codec/wm8960/README.md) | U4 · WM8960<br>Local bypass C10 (inferred) | [B1](../../../functional_block_audio_codec_wm8960/example/example_0003/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0989/README.md) |
| [Input filter](../../../../navigation/functional_block/audio/input_filter/README.md) | 6 × 100 | [B2](../../../functional_block_audio_input_filter/example/example_0003/README.md), [B3](../../../functional_block_audio_input_filter/example/example_0004/README.md), [B4](../../../functional_block_audio_input_filter/example/example_0005/README.md), [B5](../../../functional_block_audio_input_filter/example/example_0006/README.md), [B6](../../../functional_block_audio_input_filter/example/example_0007/README.md), [B7](../../../functional_block_audio_input_filter/example/example_0008/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B8](../../../functional_block_connector_i2c_qwiic/example/example_0031/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 2.2k | [B9](../../../functional_block_communication_i2c_pullups/example/example_0155/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B10](../../../functional_block_indicator_status_power/example/example_0180/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) | U3 · XC6222B331MR-G<br>Input bypass C1 · Input bypass C31 | [B11](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 1nF · 2 × 4.7uF + 2 more | [B12](../../../functional_block_analog_capacitor/example/example_0856/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0857/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0858/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0859/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0860/README.md), [B17](../../../functional_block_analog_capacitor/example/example_0861/README.md), [B18](../../../functional_block_analog_capacitor/example/example_0862/README.md), [B19](../../../functional_block_analog_capacitor/example/example_0862/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R18 · 100k | [B20](../../../functional_block_analog_rail_bias/example/example_0980/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R10 · 10Ω | [B21](../../../functional_block_analog_resistor/example/example_0582/README.md) |
| [Oscillator](../../../../navigation/functional_block/clock/oscillator/README.md) | Y1 · 24 MHz | [B22](../../../functional_block_clock_oscillator/example/example_0004/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | AVDD-ISO0 · JUMPER-SMT_2_NC_TRACE_SILK | [B23](../../../functional_block_configuration_strap/example/example_0532/README.md) |
| [Supply select](../../../../navigation/functional_block/configuration/supply_select/README.md) | SPKVDD0 · JUMPER-SMT_3_1-NC_TRACE_SILK | [B24](../../../functional_block_configuration_supply_select/example/example_0013/README.md) |
| [Analog audio header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J5 · 16 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_1521/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF · 10nF | [B27](../../../functional_block_power_supply_bypass/example/example_0990/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0990/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0990/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0991/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 4 × 220Ω | [B31](../../../functional_block_power_supply_ferrite/example/example_0123/README.md), [B32](../../../functional_block_power_supply_ferrite/example/example_0124/README.md), [B33](../../../functional_block_power_supply_ferrite/example/example_0125/README.md), [B34](../../../functional_block_power_supply_ferrite/example/example_0126/README.md) |
<!-- pattern-examples:end -->
