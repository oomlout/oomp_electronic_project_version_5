<!-- pattern-examples:start -->
# ZX Distance and Gesture Sensor PTH · example_0002

[board_pattern_sensor_optical_gesture](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e)

[<img src="../../../oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1b639e modules">](../../../oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/README.md#inside-the-board)

Source · sparkfun · 1b639e · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0122/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/README.md) | U2 · MCP6021T-E/OT | [B2](../../../functional_block_analog_amplifier/example/example_0017/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10nF · DNP | [B3](../../../functional_block_analog_capacitor/example/example_0849/README.md), [B4](../../../functional_block_analog_capacitor/example/example_0850/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0851/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × SFH4641SHORT2 | [B6](../../../functional_block_analog_diode/example/example_0359/README.md), [B7](../../../functional_block_analog_diode/example/example_0360/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100k · 1K | [B8](../../../functional_block_analog_rail_bias/example/example_0970/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0971/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0968/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0969/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R12 · 10K | [B11](../../../functional_block_configuration_address_bias/example/example_0044/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1 · 10 + 2 more | [B13](../../../functional_block_analog_resistor/example/example_0576/README.md), [B14](../../../functional_block_analog_resistor/example/example_0577/README.md), [B15](../../../functional_block_analog_resistor/example/example_0578/README.md), [B16](../../../functional_block_analog_resistor/example/example_0579/README.md), [B17](../../../functional_block_analog_resistor/example/example_0580/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | MMBT2222A · MOSFET-NCHANNEL2N7002PW | [B18](../../../functional_block_analog_transistor/example/example_0171/README.md), [B19](../../../functional_block_analog_transistor/example/example_0172/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ2 · JUMPER-PAD-2-NOYES_SILK | [B20](../../../functional_block_configuration_address/example/example_0151/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 · 3 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1513/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1514/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | 2 × LED-IR-THRUTSAL6100 | [B23](../../../functional_block_indicator_status/example/example_0363/README.md), [B24](../../../functional_block_indicator_status/example/example_0364/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF · 4.7uF | [B25](../../../functional_block_power_supply_bypass/example/example_0983/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0984/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0985/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0987/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 5 × TEST-POINT3X4 | [B30](../../../functional_block_test_contact/example/example_0587/README.md), [B31](../../../functional_block_test_contact/example/example_0589/README.md), [B32](../../../functional_block_test_contact/example/example_0590/README.md), [B33](../../../functional_block_test_contact/example/example_0591/README.md), [B34](../../../functional_block_test_contact/example/example_0592/README.md) |
| [Device](../../../../navigation/functional_block/unresolved/device/README.md) | 2 × DMC2700UDM · BRM-2A18VERT + 2 more<br>Local bypass C8 (inferred) | [B35](../../../functional_block_unresolved_device/example/example_0019/README.md), [B36](../../../functional_block_unresolved_device/example/example_0020/README.md), [B37](../../../functional_block_unresolved_device/example/example_0021/README.md), [B38](../../../functional_block_unresolved_device/example/example_0022/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0986/README.md), [B39](../../../functional_block_unresolved_device/example/example_0023/README.md) |
<!-- pattern-examples:end -->
