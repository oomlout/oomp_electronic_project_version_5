<!-- pattern-examples:start -->
# Spark Fun Si4707 Breakout · example_0001

[board_pattern_radio_receiver](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_si4707_breakout_spark_fun_si4707_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55f248)

[<img src="../../../oomp_project_github_sparkfun_si4707_breakout_spark_fun_si4707_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="55f248 modules">](../../../oomp_project_github_sparkfun_si4707_breakout_spark_fun_si4707_breakout_current/README.md#inside-the-board)

Source · sparkfun · 55f248 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_si4707_breakout_spark_fun_si4707_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal_network/example/example_0017/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R6 · 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0185/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | U3 · TPA6111<br>Local bypass C11 (inferred) | [B3](../../../functional_block_audio_amplifier/example/example_0043/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_1305/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B4](../../../functional_block_analog_rail_bias/example/example_1265/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_1266/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 2k | [B6](../../../functional_block_analog_resistor/example/example_0726/README.md), [B7](../../../functional_block_analog_resistor/example/example_0727/README.md), [B8](../../../functional_block_analog_resistor/example/example_0728/README.md), [B9](../../../functional_block_analog_resistor/example/example_0729/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/inductor/README.md) | L1 · 56nH | [B10](../../../functional_block_communication_radio_inductor/example/example_0004/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/si4707/README.md) | U1 · SI4707<br>Local bypass C1 (inferred) | [B11](../../../functional_block_communication_radio_si4707/example/example_0001/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_1090/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ2 · SOLDERJUMPER_2WAYS | [B12](../../../functional_block_configuration_strap/example/example_0663/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | U2 · AUDIO-JACKSMD2 | [B13](../../../functional_block_connector_audio/example/example_0038/README.md) |
| [Header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 3 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1866/README.md), [B15](../../../functional_block_connector_header/example/example_1867/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J3 · 8 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_1868/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B18](../../../functional_block_power_supply_bypass/example/example_1305/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D1 · CM1213 | [B20](../../../functional_block_protection_transient_suppression/example/example_0048/README.md) |
<!-- pattern-examples:end -->
