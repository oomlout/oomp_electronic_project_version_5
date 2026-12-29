<!-- pattern-examples:start -->
# Artemis Dev Kit · example_0016

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce)

[<img src="../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a081ce modules">](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md#inside-the-board)

Source · sparkfun · a081ce · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB | [B1](../../../functional_block_connector_usb/example/example_0309/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 16MHz · 32.768kHz | [B2](../../../functional_block_clock_crystal/example/example_0154/README.md), [B3](../../../functional_block_clock_crystal/example/example_0155/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J6 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0080/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × BLUE · GREEN + 1 more | [B5](../../../functional_block_indicator_activity/example/example_0755/README.md), [B6](../../../functional_block_indicator_activity/example/example_0756/README.md), [B7](../../../functional_block_indicator_activity/example/example_0757/README.md), [B9](../../../functional_block_indicator_activity/example/example_0758/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B8](../../../functional_block_indicator_status_power/example/example_0295/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/artemis/README.md) | U2 · ARTEMIS_MODULESMD | [B10](../../../functional_block_controller_module_artemis/example/example_0009/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U5 · 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0122/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U4 · AP2127K-1.8V<br>Input bypass C18 · Output bypass C19 | [B12](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0029/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis2dh12/README.md) | U3 · LIS2DH12<br>Local bypass C16 · Local bypass C17 | [B13](../../../functional_block_sensor_motion_lis2dh12/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 1.0uF | [B14](../../../functional_block_analog_capacitor/example/example_1422/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1423/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1424/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1248/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10k | [B18](../../../functional_block_analog_rail_bias/example/example_1644/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1645/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1646/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1647/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 33 · 5.62k | [B22](../../../functional_block_analog_resistor/example/example_0995/README.md), [B23](../../../functional_block_analog_resistor/example/example_0996/README.md), [B24](../../../functional_block_analog_resistor/example/example_0997/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | E1 · SPH0641LM4H-1 | [B25](../../../functional_block_audio_microphone/example/example_0026/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK | [B26](../../../functional_block_configuration_strap/example/example_0852/README.md), [B27](../../../functional_block_configuration_strap/example/example_0853/README.md) |
| [Fpc](../../../../navigation/functional_block/connector/fpc/README.md) | J7 · CAMERA-HIMAXBOTTOM-CONTACT | [B28](../../../functional_block_connector_fpc/example/example_0021/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_2448/README.md), [B32](../../../functional_block_connector_header/example/example_2448/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 2 × 12 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2449/README.md), [B31](../../../functional_block_connector_header/example/example_2449/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | J4 · 16 pads | [B33](../../../functional_block_connector_header/example/example_2450/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | 2 × 24 pads | [B34](../../../functional_block_connector_header_io/example/example_0024/README.md), [B35](../../../functional_block_connector_header_io/example/example_0025/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 4 × 12 pads · 2.54 mm | [B36](../../../functional_block_connector_header_io/example/example_0026/README.md), [B37](../../../functional_block_connector_header_io/example/example_0027/README.md), [B38](../../../functional_block_connector_header_io/example/example_0026/README.md), [B39](../../../functional_block_connector_header_io/example/example_0027/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | 2 × 2 × 5 · 1.27 mm | [B40](../../../functional_block_connector_header_swd/example/example_0030/README.md), [B41](../../../functional_block_connector_header_swd/example/example_0031/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · TGT_RST | [B42](../../../functional_block_input_switch/example/example_0627/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 2 × 1.0uF + 2 more | [B43](../../../functional_block_power_supply_bypass/example/example_1321/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1321/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1190/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_1190/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_1241/README.md) |
| [Debug controller](../../../../navigation/functional_block/programming/debug_controller/README.md) | U1 · DAPLINK_KL26Z128VFM4<br>Local bypass C7 (inferred) | [B50](../../../functional_block_programming_debug_controller/example/example_0002/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_1321/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D6 · PRTR5V0U2F | [B51](../../../functional_block_protection_transient_suppression/example/example_0076/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | INTFC_SWDCLK · INTFC_SWDIO | [B52](../../../functional_block_test_contact/example/example_0877/README.md), [B53](../../../functional_block_test_contact/example/example_0878/README.md) |
<!-- pattern-examples:end -->
