<!-- pattern-examples:start -->
# Adafruit PCM510x I2 S DAC · example_0005

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16b84b)

[<img src="../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/oomp_normalized/presentation/module_square.svg" width="540" alt="16b84b modules">](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/README.md#inside-the-board)

Source · adafruit · 16b84b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [DAC](../../../../navigation/functional_block/audio/dac/README.md) | X1 · PCM510XA | [B1](../../../functional_block_audio_dac/example/example_0001/README.md) |
| [Filter](../../../../navigation/functional_block/audio/filter/README.md) | R4 · 470 | [B2](../../../functional_block_audio_filter/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C11 · Output bypass C12 | [B3](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10k | [B4](../../../functional_block_analog_rail_bias/example/example_0062/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_0063/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0064/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0065/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0066/README.md) |
| [Trrs](../../../../navigation/functional_block/connector/audio/trrs/README.md) | X3 · TRRS_2SWITCH_PJ332A | [B9](../../../functional_block_connector_audio_trrs/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0122/README.md) |
| [I²S header](../../../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | JP2 · 8 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0123/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B12](../../../functional_block_power_supply_bypass/example/example_0097/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0099/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 2 × 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0098/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0098/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0732/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0732/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · Ferrite | [B18](../../../functional_block_power_supply_ferrite/example/example_0007/README.md) |
<!-- pattern-examples:end -->
