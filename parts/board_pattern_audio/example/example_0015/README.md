<!-- pattern-examples:start -->
# Adafruit PCM5122 I2 S DAC · example_0015

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50)

[<img src="../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/oomp_normalized/presentation/module_square.svg" width="540" alt="416d50 modules">](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/README.md#inside-the-board)

Source · adafruit · 416d50 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [DAC](../../../../navigation/functional_block/audio/dac/README.md) | U1 · PCM5122<br>Local bypass C19 (inferred) · Local bypass C21 (inferred) | [B1](../../../functional_block_audio_dac/example/example_0003/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0732/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0098/README.md) |
| [Filter](../../../../navigation/functional_block/audio/filter/README.md) | R4 · 470 | [B2](../../../functional_block_audio_filter/example/example_0004/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 3 × 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0080/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0081/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0082/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C11 · Output bypass C12 | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER | [B7](../../../functional_block_configuration_strap/example/example_0102/README.md) |
| [Trrs](../../../../navigation/functional_block/connector/audio/trrs/README.md) | X3 · TRRS_2SWITCH_PJ332A | [B8](../../../functional_block_connector_audio_trrs/example/example_0002/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 10 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0372/README.md) |
| [I²S header](../../../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | JP3 · 10 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0373/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 0.1uF | [B11](../../../functional_block_power_supply_bypass/example/example_0097/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C22 · 10uF | [B14](../../../functional_block_power_supply_bypass/example/example_0732/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · Ferrite | [B15](../../../functional_block_power_supply_ferrite/example/example_0007/README.md) |
<!-- pattern-examples:end -->
