<!-- pattern-examples:start -->
# Top p HAT · example_0024

[board_pattern](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e)

[<img src="../../../oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8a289e modules">](../../../oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/README.md#inside-the-board)

Source · sparkfun · 8a289e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0059/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0237/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny84/README.md) | U5 · ATTINY84 | [B3](../../../functional_block_controller_microcontroller_attiny84/example/example_0005/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | J3 · 2.4" TFT | [B4](../../../functional_block_display_panel/example/example_0055/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 2.2uF + 1 more | [B5](../../../functional_block_analog_capacitor/example/example_1361/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1361/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1363/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1364/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1365/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1362/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B11](../../../functional_block_analog_rail_bias/example/example_1552/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_2082/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q2 · 1.1A/60V/600mΩ | [B13](../../../functional_block_analog_transistor/example/example_0265/README.md) |
| [Codec](../../../../navigation/functional_block/audio/codec/README.md) | U4 · WM8960<br>Local bypass C3 (inferred) | [B14](../../../functional_block_audio_codec/example/example_0002/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0959/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | 2 × ADMP401 | [B15](../../../functional_block_audio_microphone/example/example_0023/README.md), [B16](../../../functional_block_audio_microphone/example/example_0024/README.md) |
| [Speaker](../../../../navigation/functional_block/audio/speaker/README.md) | LS2 · CVS-1508 | [B17](../../../functional_block_audio_speaker/example/example_0012/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 24 MHz | [B18](../../../functional_block_clock_crystal/example/example_0141/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | U1 · 40 pads | [B19](../../../functional_block_connector_header_raspberry_pi/example/example_0017/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · Joystick | [B20](../../../functional_block_input_switch/example/example_0593/README.md), [B21](../../../functional_block_input_switch/example/example_0594/README.md), [B22](../../../functional_block_input_switch/example/example_0595/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | 6 × WS2812B | [B23](../../../functional_block_lighting_addressable_led_ws2812/example/example_0085/README.md), [B24](../../../functional_block_lighting_addressable_led_ws2812/example/example_0086/README.md), [B25](../../../functional_block_lighting_addressable_led_ws2812/example/example_0087/README.md), [B26](../../../functional_block_lighting_addressable_led_ws2812/example/example_0088/README.md), [B27](../../../functional_block_lighting_addressable_led_ws2812/example/example_0089/README.md), [B28](../../../functional_block_lighting_addressable_led_ws2812/example/example_0090/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF · 10nF | [B29](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0959/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_0959/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1191/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 4.7uF | [B34](../../../functional_block_power_supply_bypass/example/example_1215/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1215/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J2 · AVR_SPI_PROG_3X2TESTPOINTS | [B36](../../../functional_block_programming_debug_port/example/example_0038/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 15 × TEST-POINT3X5 | [B37](../../../functional_block_test_contact/example/example_0644/README.md), [B38](../../../functional_block_test_contact/example/example_0843/README.md), [B39](../../../functional_block_test_contact/example/example_0844/README.md), [B40](../../../functional_block_test_contact/example/example_0845/README.md), [B41](../../../functional_block_test_contact/example/example_0846/README.md), [B42](../../../functional_block_test_contact/example/example_0847/README.md), [B43](../../../functional_block_test_contact/example/example_0848/README.md), [B44](../../../functional_block_test_contact/example/example_0643/README.md), [B45](../../../functional_block_test_contact/example/example_0849/README.md), [B46](../../../functional_block_test_contact/example/example_0850/README.md), [B47](../../../functional_block_test_contact/example/example_0851/README.md), [B48](../../../functional_block_test_contact/example/example_0852/README.md), [B49](../../../functional_block_test_contact/example/example_0853/README.md), [B50](../../../functional_block_test_contact/example/example_0854/README.md), [B51](../../../functional_block_test_contact/example/example_0855/README.md) |
<!-- pattern-examples:end -->
