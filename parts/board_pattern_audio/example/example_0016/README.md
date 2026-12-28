<!-- pattern-examples:start -->
# PCM1803 A Breakout · example_0016

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e)

[<img src="../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="47af0e modules">](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/README.md#inside-the-board)

Source · sparkfun · 47af0e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · 3.3V_REG | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0062/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · 5V_REG<br>Input bypass C1 · Input bypass C2 · Output bypass C5 | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0063/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 10uF | [B3](../../../functional_block_analog_capacitor/example/example_1020/README.md), [B4](../../../functional_block_analog_capacitor/example/example_1021/README.md), [B5](../../../functional_block_analog_capacitor/example/example_1022/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1023/README.md) |
| [ADC](../../../../navigation/functional_block/audio/adc/README.md) | U3 · PCM1803SMD<br>Local bypass C7 (inferred) | [B7](../../../functional_block_audio_adc/example/example_0001/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_1060/README.md) |
| [Oscillator](../../../../navigation/functional_block/clock/oscillator/README.md) | U4 · 24.576MHz OSCILLATOR | [B8](../../../functional_block_clock_oscillator/example/example_0006/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ3 · SOLDERJUMPERTRACE | [B9](../../../functional_block_configuration_strap/example/example_0640/README.md) |
| [I²S header](../../../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_1774/README.md) |
| [Header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_1775/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_1061/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_1062/README.md) |
<!-- pattern-examples:end -->
