<!-- pattern-examples:start -->
# Adafruit MAX9744 · example_0035

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588)

[<img src="../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b32588 modules">](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/README.md#inside-the-board)

Source · adafruit · b32588 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/max9744/README.md) | U1 · MAX9744 | [B1](../../../functional_block_audio_amplifier_max9744/example/example_0001/README.md) |
| [Input filter](../../../../navigation/functional_block/audio/input_filter/README.md) | 2 × 20K | [B2](../../../functional_block_audio_input_filter/example/example_0001/README.md), [B3](../../../functional_block_audio_input_filter/example/example_0002/README.md) |
| [Output filter](../../../../navigation/functional_block/audio/output_filter/README.md) | 4 × MPZ2012S221A | [B4](../../../functional_block_audio_output_filter/example/example_0014/README.md), [B5](../../../functional_block_audio_output_filter/example/example_0015/README.md), [B6](../../../functional_block_audio_output_filter/example/example_0016/README.md), [B7](../../../functional_block_audio_output_filter/example/example_0017/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | BSS138 · BS138 | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0045/README.md), [B9](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0046/README.md) |
| [Inverter](../../../../navigation/functional_block/level_translation/inverter/README.md) | Q4 · BSS138 | [B10](../../../functional_block_level_translation_inverter/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C4 | [B11](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0023/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 4 × 1N4148 | [B12](../../../functional_block_analog_diode/example/example_0240/README.md), [B13](../../../functional_block_analog_diode/example/example_0241/README.md), [B14](../../../functional_block_analog_diode/example/example_0242/README.md), [B15](../../../functional_block_analog_diode/example/example_0243/README.md) |
| [Potentiometer](../../../../navigation/functional_block/analog/potentiometer/README.md) | VR1 · Must be &lt;1Kohm | [B16](../../../functional_block_analog_potentiometer/example/example_0005/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 10K | [B17](../../../functional_block_configuration_address_bias/example/example_0021/README.md), [B18](../../../functional_block_configuration_address_bias/example/example_0022/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B19](../../../functional_block_analog_rail_bias/example/example_0533/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0534/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | SJ5 · SOLDERJUMPER | [B21](../../../functional_block_configuration_mode/example/example_0030/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER | [B22](../../../functional_block_configuration_strap/example/example_0310/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B23](../../../functional_block_configuration_address/example/example_0091/README.md), [B24](../../../functional_block_configuration_address/example/example_0092/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X2 · 3.5mm | [B25](../../../functional_block_connector_audio/example/example_0020/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 14 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_0913/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | CN1 · 2.1mm | [B27](../../../functional_block_connector_power_barrel/example/example_0006/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 2 × 3.5mm · SPKLEFT + 1 more | [B28](../../../functional_block_connector_terminal/example/example_0108/README.md), [B29](../../../functional_block_connector_terminal/example/example_0109/README.md), [B30](../../../functional_block_connector_terminal/example/example_0110/README.md), [B31](../../../functional_block_connector_terminal/example/example_0111/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10µF · 330µF | [B32](../../../functional_block_power_supply_bypass/example/example_0116/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0659/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · MPZ2012S221A | [B34](../../../functional_block_power_supply_ferrite/example/example_0087/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | Q1 · AOD417 | [B35](../../../functional_block_power_supply_input_switch/example/example_0013/README.md) |
<!-- pattern-examples:end -->
