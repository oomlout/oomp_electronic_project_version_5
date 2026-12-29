<!-- pattern-examples:start -->
# Raspberry Pi Pico 2040 · example_0006

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741)

[<img src="../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/presentation/module_square.svg" width="540" alt="231741 modules">](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/README.md#inside-the-board)

Source · hanqaqa · 231741 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle_USB2.0 | [B1](../../../functional_block_connector_usb/example/example_0176/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz | [B2](../../../functional_block_clock_crystal/example/example_0074/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · LED | [B3](../../../functional_block_indicator_status_power/example/example_0142/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × LED | [B4](../../../functional_block_indicator_activity/example/example_0347/README.md), [B5](../../../functional_block_indicator_activity/example/example_0348/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | U2 · RP2040<br>Local bypass C1 · Local bypass C2 · Local bypass C3 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0020/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6206/README.md) | U1 · XC6206P332MR | [B7](../../../functional_block_power_supply_linear_regulator_xc6206/example/example_0002/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · D_Schottky | [B8](../../../functional_block_analog_diode/example/example_0316/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 1k · 2 × 5.1k | [B9](../../../functional_block_analog_rail_bias/example/example_0753/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0754/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0755/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0756/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 1k · 2 × 27R + 1 more | [B13](../../../functional_block_analog_resistor/example/example_0406/README.md), [B14](../../../functional_block_analog_resistor/example/example_0407/README.md), [B15](../../../functional_block_analog_resistor/example/example_0408/README.md), [B16](../../../functional_block_analog_resistor/example/example_0409/README.md), [B17](../../../functional_block_analog_resistor/example/example_0410/README.md), [B18](../../../functional_block_analog_resistor/example/example_0411/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 20 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1289/README.md), [B20](../../../functional_block_connector_header/example/example_1290/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J5 · 3 pads · 2.54 mm | [B21](../../../functional_block_connector_header_swd/example/example_0011/README.md) |
| [Data only · JST SH](../../../../navigation/functional_block/connector/data/jst/sh/1_mm/README.md) | J6 · 3 pads · 1 mm | [B22](../../../functional_block_connector_jst/example/example_0083/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × SW_Push | [B23](../../../functional_block_input_switch/example/example_0434/README.md), [B24](../../../functional_block_input_switch/example/example_0435/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · W25Q16JVUXIQ<br>Local bypass C15 (inferred) | [B25](../../../functional_block_memory_flash/example/example_0039/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0878/README.md) |
| [+3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 100nF · 1uF | [B26](../../../functional_block_power_supply_bypass/example/example_0878/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0878/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0878/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0878/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0879/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 14 × ~ | [B32](../../../functional_block_test_contact/example/example_0435/README.md), [B33](../../../functional_block_test_contact/example/example_0436/README.md), [B34](../../../functional_block_test_contact/example/example_0437/README.md), [B35](../../../functional_block_test_contact/example/example_0438/README.md), [B36](../../../functional_block_test_contact/example/example_0439/README.md), [B37](../../../functional_block_test_contact/example/example_0440/README.md), [B38](../../../functional_block_test_contact/example/example_0441/README.md), [B39](../../../functional_block_test_contact/example/example_0442/README.md), [B40](../../../functional_block_test_contact/example/example_0443/README.md), [B41](../../../functional_block_test_contact/example/example_0444/README.md), [B42](../../../functional_block_test_contact/example/example_0445/README.md), [B43](../../../functional_block_test_contact/example/example_0440/README.md), [B44](../../../functional_block_test_contact/example/example_0446/README.md), [B45](../../../functional_block_test_contact/example/example_0447/README.md) |
<!-- pattern-examples:end -->
