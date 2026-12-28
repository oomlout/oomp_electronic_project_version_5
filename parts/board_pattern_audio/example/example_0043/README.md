<!-- pattern-examples:start -->
# Adafruit TLV320 DAC3100 I2 S DAC · example_0043

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20)

[<img src="../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d9dc20 modules">](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md#inside-the-board)

Source · adafruit · d9dc20 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [DAC](../../../../navigation/functional_block/audio/dac/README.md) | U1 · TLV320DAC3100<br>Local bypass C16 (inferred) · Local bypass C22 (inferred) | [B1](../../../functional_block_audio_dac/example/example_0005/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0720/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0099/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | SJ1 · SOLDERJUMPER_2WAY | [B2](../../../functional_block_configuration_mode/example/example_0035/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R8 · 10k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0074/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U3 · AP2127K-1.8<br>Input bypass C3 · Output bypass C15 · Output bypass C4 | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0023/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C11 · Output bypass C12 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0001/README.md) |
| [Trrs](../../../../navigation/functional_block/connector/audio/trrs/README.md) | X3 · TRRS_2SWITCH_PJ332A | [B6](../../../functional_block_connector_audio_trrs/example/example_0004/README.md) |
| [DAC bus and speaker header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP3 · 10 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_1101/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1102/README.md) |
| [Data only · JST PH](../../../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B9](../../../functional_block_connector_jst/example/example_0070/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B11](../../../functional_block_power_supply_bypass/example/example_0097/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0097/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C19 · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0721/README.md) |
<!-- pattern-examples:end -->
