<!-- pattern-examples:start -->
# Papa Soundie · example_0003

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12f2a8)

[<img src="../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/presentation/module_square.svg" width="540" alt="12f2a8 modules">](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md#inside-the-board)

Source · sparkfun · 12f2a8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Output filter](../../../../navigation/functional_block/audio/output_filter/README.md) | 2 × 470 | [B1](../../../functional_block_audio_output_filter/example/example_0018/README.md), [B2](../../../functional_block_audio_output_filter/example/example_0019/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz | [B3](../../../functional_block_clock_crystal/example/example_0083/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B4](../../../functional_block_programming_reset/example/example_0109/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × RED · GREEN | [B5](../../../functional_block_indicator_activity/example/example_0383/README.md), [B6](../../../functional_block_indicator_activity/example/example_0384/README.md), [B7](../../../functional_block_indicator_activity/example/example_0385/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328p/README.md) | U1 · ATMEGA328P_TQFP | [B8](../../../functional_block_controller_microcontroller_atmega328p/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Output bypass C14 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0078/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1.0uF · 2 × 10nF + 3 more | [B10](../../../functional_block_analog_capacitor/example/example_0805/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0806/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0807/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0808/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0809/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0810/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0811/README.md), [B17](../../../functional_block_analog_capacitor/example/example_0812/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 15 × 100k · 1M | [B18](../../../functional_block_analog_rail_bias/example/example_0898/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0899/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0900/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0901/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0902/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_0903/README.md), [B25](../../../functional_block_analog_rail_bias/example/example_0904/README.md), [B26](../../../functional_block_analog_rail_bias/example/example_0905/README.md), [B27](../../../functional_block_analog_rail_bias/example/example_0906/README.md), [B28](../../../functional_block_analog_rail_bias/example/example_0907/README.md), [B29](../../../functional_block_analog_rail_bias/example/example_0908/README.md), [B30](../../../functional_block_analog_rail_bias/example/example_0909/README.md), [B31](../../../functional_block_analog_rail_bias/example/example_0910/README.md), [B33](../../../functional_block_analog_rail_bias/example/example_0911/README.md), [B34](../../../functional_block_analog_rail_bias/example/example_0912/README.md), [B35](../../../functional_block_analog_rail_bias/example/example_0913/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 100k | [B23](../../../functional_block_configuration_address_bias/example/example_0041/README.md), [B32](../../../functional_block_configuration_address_bias/example/example_0042/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 20 · 10 | [B36](../../../functional_block_analog_resistor/example/example_0488/README.md), [B37](../../../functional_block_analog_resistor/example/example_0489/README.md), [B38](../../../functional_block_analog_resistor/example/example_0490/README.md) |
| [Decoder](../../../../navigation/functional_block/audio/decoder/vs1000d/README.md) | U2 · VS1000D | [B39](../../../functional_block_audio_decoder_vs1000d/example/example_0001/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Y2 · 8MHz | [B40](../../../functional_block_clock_resonator/example/example_0020/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | J1 · Audio Jack | [B41](../../../functional_block_connector_audio/example/example_0027/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J12 · 1 pads | [B42](../../../functional_block_connector_header/example/example_1411/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | J10 · 2 pads · 2.54 mm | [B43](../../../functional_block_connector_header/example/example_1412/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 6 pads · 2.54 mm | [B44](../../../functional_block_connector_header/example/example_1413/README.md), [B51](../../../functional_block_connector_header_uart/example/example_0001/README.md) |
| [Stereo output header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J3 · 2 pads · 2.54 mm | [B45](../../../functional_block_connector_header/example/example_1414/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B46](../../../functional_block_connector_header/example/example_2178/README.md), [B48](../../../functional_block_connector_header/example/example_1416/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J8 · 2 pads · 2.54 mm | [B47](../../../functional_block_connector_header/example/example_1415/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J7 · 4 pads · 2.54 mm | [B49](../../../functional_block_connector_header/example/example_1417/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J6 · 5 pads · 2.54 mm | [B50](../../../functional_block_connector_header/example/example_1418/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · 4MB Flash | [B52](../../../functional_block_memory_flash/example/example_0041/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J2 · MICRO-SD_CARD_SOCKET | [B53](../../../functional_block_memory_removable/example/example_0062/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B54](../../../functional_block_power_supply_bypass/example/example_0960/README.md) |
| [DVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 10uF | [B55](../../../functional_block_power_supply_bypass/example/example_0961/README.md) |
<!-- pattern-examples:end -->
