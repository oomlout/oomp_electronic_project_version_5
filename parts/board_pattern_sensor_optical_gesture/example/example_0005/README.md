<!-- pattern-examples:start -->
# ZX Gesture Sensor SMD · example_0005

[board_pattern_sensor_optical_gesture](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_zx_gesture_sensor_smd_zx_gesture_sensor_smd_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6)

[<img src="../../../oomp_project_github_sparkfun_zx_gesture_sensor_smd_zx_gesture_sensor_smd_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b1b4a6 modules">](../../../oomp_project_github_sparkfun_zx_gesture_sensor_smd_zx_gesture_sensor_smd_current/README.md#inside-the-board)

Source · sparkfun · b1b4a6 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_zx_gesture_sensor_smd_zx_gesture_sensor_smd_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0271/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/README.md) | U2 · MCP6021T-E/OT | [B2](../../../functional_block_analog_amplifier/example/example_0030/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10nF | [B3](../../../functional_block_analog_capacitor/example/example_1454/README.md), [B4](../../../functional_block_analog_capacitor/example/example_1455/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × SFH4641SHORT2 | [B5](../../../functional_block_analog_diode/example/example_0512/README.md), [B6](../../../functional_block_analog_diode/example/example_0513/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100k · 1K | [B7](../../../functional_block_analog_rail_bias/example/example_1701/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1703/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1704/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1702/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R12 · 10K | [B10](../../../functional_block_configuration_address_bias/example/example_0079/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 1K · 2 × 1 + 2 more | [B12](../../../functional_block_analog_resistor/example/example_1018/README.md), [B13](../../../functional_block_analog_resistor/example/example_1019/README.md), [B14](../../../functional_block_analog_resistor/example/example_1020/README.md), [B15](../../../functional_block_analog_resistor/example/example_1021/README.md), [B16](../../../functional_block_analog_resistor/example/example_1022/README.md), [B17](../../../functional_block_analog_resistor/example/example_1023/README.md), [B18](../../../functional_block_analog_resistor/example/example_1024/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | MMBT2222A · MOSFET-NCHANNEL2N7002PW | [B19](../../../functional_block_analog_transistor/example/example_0281/README.md), [B20](../../../functional_block_analog_transistor/example/example_0282/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ2 · JUMPER-PAD-2-NOYES_SILK | [B21](../../../functional_block_configuration_address/example/example_0230/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 5 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2505/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_2506/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF | [B24](../../../functional_block_power_supply_bypass/example/example_1265/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1266/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1267/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1268/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 5 × TEST-POINT3X4 | [B29](../../../functional_block_test_contact/example/example_0912/README.md), [B30](../../../functional_block_test_contact/example/example_0913/README.md), [B31](../../../functional_block_test_contact/example/example_0914/README.md), [B32](../../../functional_block_test_contact/example/example_0915/README.md), [B33](../../../functional_block_test_contact/example/example_0916/README.md) |
| [Device](../../../../navigation/functional_block/unresolved/device/README.md) | 2 × DMC2700UDM · PIC16F1823-14PINTSSOP + 1 more<br>Local bypass C7 (inferred) | [B34](../../../functional_block_unresolved_device/example/example_0130/README.md), [B35](../../../functional_block_unresolved_device/example/example_0131/README.md), [B36](../../../functional_block_unresolved_device/example/example_0132/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1269/README.md), [B37](../../../functional_block_unresolved_device/example/example_0133/README.md) |
<!-- pattern-examples:end -->
