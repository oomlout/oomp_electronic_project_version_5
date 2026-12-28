<!-- pattern-examples:start -->
# Spark Fun Si4703 Eval · example_0002

[board_pattern_radio_receiver](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f)

[<img src="../../../oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7e0f2f modules">](../../../oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/README.md#inside-the-board)

Source · sparkfun · 7e0f2f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal_network/example/example_0021/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0227/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | U3 · TPA6111<br>Local bypass C6 (inferred) | [B3](../../../functional_block_audio_amplifier/example/example_0047/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_1174/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C5 · 1nF | [B4](../../../functional_block_analog_capacitor/example/example_1253/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B5](../../../functional_block_analog_rail_bias/example/example_1474/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_1475/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 330 | [B7](../../../functional_block_analog_resistor/example/example_0884/README.md), [B8](../../../functional_block_analog_resistor/example/example_0886/README.md), [B9](../../../functional_block_analog_resistor/example/example_0887/README.md), [B10](../../../functional_block_analog_resistor/example/example_0885/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/inductor/README.md) | L1 · 270nH | [B11](../../../functional_block_communication_radio_inductor/example/example_0005/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/si4703/README.md) | U1 · SI4703 | [B12](../../../functional_block_communication_radio_si4703/example/example_0001/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | U4 · AUDIO-JACKSMD2 | [B13](../../../functional_block_connector_audio/example/example_0041/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_2176/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 22nF | [B15](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_1175/README.md) |
<!-- pattern-examples:end -->
