<!-- pattern-examples:start -->
# mp3 trigger · example_0029

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92e5f0)

[<img src="../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/oomp_normalized/presentation/module_square.svg" width="540" alt="92e5f0 modules">](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/README.md#inside-the-board)

Source · sparkfun · 92e5f0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Q1 · 12.288MHz | [B1](../../../functional_block_clock_crystal/example/example_0144/README.md) |
| [Multiplexer](../../../../navigation/functional_block/logic/multiplexer/README.md) | U3 · MUX-74HC4067SMD<br>Local bypass C4 (inferred) | [B2](../../../functional_block_logic_multiplexer/example/example_0003/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Output filter](../../../../navigation/functional_block/audio/output_filter/README.md) | AudioLeft · AudioRight | [B3](../../../functional_block_audio_output_filter/example/example_0033/README.md), [B4](../../../functional_block_audio_output_filter/example/example_0034/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | LED2 · GREEN | [B5](../../../functional_block_indicator_activity/example/example_0711/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0282/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/psoc/README.md) | U1 · CY8C29466<br>Local bypass C1 (inferred) | [B7](../../../functional_block_controller_microcontroller_psoc/example/example_0001/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · 1.8V Reg | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0091/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U4 · LM1117 | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0092/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 10nF + 2 more | [B10](../../../functional_block_analog_capacitor/example/example_1379/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1380/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0809/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1381/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1382/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1383/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1384/README.md) |
| [I2c bias](../../../../navigation/functional_block/communication/i2c_bias/README.md) | 2 × 100k | [B17](../../../functional_block_communication_i2c_bias/example/example_0010/README.md), [B18](../../../functional_block_communication_i2c_bias/example/example_0011/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100k · 10K + 3 more | [B19](../../../functional_block_analog_rail_bias/example/example_1580/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1581/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1582/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1583/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1584/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1585/README.md), [B25](../../../functional_block_analog_rail_bias/example/example_1586/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 100 · 3 × 20 | [B26](../../../functional_block_analog_resistor/example/example_0970/README.md), [B27](../../../functional_block_analog_resistor/example/example_0971/README.md), [B28](../../../functional_block_analog_resistor/example/example_0972/README.md), [B29](../../../functional_block_analog_resistor/example/example_0973/README.md), [B30](../../../functional_block_analog_resistor/example/example_0974/README.md), [B31](../../../functional_block_analog_resistor/example/example_0490/README.md) |
| [Codec](../../../../navigation/functional_block/audio/codec/vs1063/README.md) | U7 · VS1063 | [B32](../../../functional_block_audio_codec_vs1063/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | AudioGND · UART Power | [B33](../../../functional_block_configuration_strap/example/example_0821/README.md), [B34](../../../functional_block_configuration_strap/example/example_0822/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | JP2 · AUDIO-JACK | [B35](../../../functional_block_connector_audio/example/example_0043/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/barrel/README.md) | J1 · POWER_JACKTOE | [B36](../../../functional_block_connector_barrel/example/example_0008/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP3 · 6 pads · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_2352/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP9 · 5 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_2353/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | U10 · 18 pads · 2.54 mm | [B39](../../../functional_block_connector_header/example/example_2354/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | U9 · 18 pads · 2.54 mm | [B40](../../../functional_block_connector_header/example/example_2355/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP5 · 2 pads · 2.54 mm | [B41](../../../functional_block_connector_header/example/example_2356/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · NAV_SWITCHSMD | [B42](../../../functional_block_input_switch/example/example_0608/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | U2 · USD-SOCKET | [B43](../../../functional_block_memory_removable/example/example_0087/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B45](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_1227/README.md) |
| [Switch](../../../../navigation/functional_block/power_supply/switch/README.md) | S2 · DPDT | [B49](../../../functional_block_power_supply_switch/example/example_0008/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · PTC | [B50](../../../functional_block_protection_overcurrent/example/example_0058/README.md) |
<!-- pattern-examples:end -->
