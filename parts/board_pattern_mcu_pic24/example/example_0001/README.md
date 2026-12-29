<!-- pattern-examples:start -->
# IOIO OTG · example_0001

[board_pattern_mcu_pic24](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=149812)

[<img src="../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/oomp_normalized/presentation/module_square.svg" width="540" alt="149812 modules">](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/README.md#inside-the-board)

Source · sparkfun · 149812 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D5 · Red | [B1](../../../functional_block_indicator_status_power/example/example_0169/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D3 · Yellow | [B2](../../../functional_block_indicator_activity/example/example_0387/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/pic24/README.md) | U1 · PIC24FJ256GB206<br>Local bypass C2 (inferred) · Local bypass C3 (inferred) · Local bypass C5 (inferred) | [B3](../../../functional_block_controller_microcontroller_pic24/example/example_0001/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5216/README.md) | U3 · MIC5216<br>Output bypass C10 | [B4](../../../functional_block_power_supply_linear_regulator_mic5216/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF + 1 more | [B5](../../../functional_block_analog_capacitor/example/example_0816/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0817/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0818/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | B340A · DZ2J160M0L | [B8](../../../functional_block_analog_diode/example/example_0347/README.md), [B9](../../../functional_block_analog_diode/example/example_0348/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 10K + 2 more | [B10](../../../functional_block_analog_rail_bias/example/example_0919/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0920/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0921/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0922/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R8 · 470 | [B14](../../../functional_block_analog_resistor/example/example_0499/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2N7002PW · IRLML2244 + 1 more | [B15](../../../functional_block_analog_transistor/example/example_0162/README.md), [B16](../../../functional_block_analog_transistor/example/example_0163/README.md), [B17](../../../functional_block_analog_transistor/example/example_0164/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP19 · 2 pads · 2 mm | [B18](../../../functional_block_connector_contact/example/example_0123/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B19](../../../functional_block_connector_header/example/example_1444/README.md), [B20](../../../functional_block_connector_header/example/example_1445/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | JP3 · 1 pads | [B21](../../../functional_block_connector_header/example/example_1440/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 3 × 3 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1446/README.md), [B24](../../../functional_block_connector_header/example/example_1447/README.md), [B25](../../../functional_block_connector_header/example/example_1448/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 3 × 3 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_1809/README.md), [B26](../../../functional_block_connector_header/example/example_1809/README.md), [B27](../../../functional_block_connector_header/example/example_1809/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 11 pads · 2.54 mm · 16 pads · 2.54 mm + 1 more | [B28](../../../functional_block_connector_header/example/example_1449/README.md), [B29](../../../functional_block_connector_header/example/example_1450/README.md), [B30](../../../functional_block_connector_header/example/example_1451/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP21 · AB MICRO USB | [B31](../../../functional_block_connector_usb/example/example_0198/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH_SPDT | [B32](../../../functional_block_input_switch/example/example_0456/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B35](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B37](../../../functional_block_power_supply_bypass/example/example_0964/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1080/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10uF | [B39](../../../functional_block_power_supply_bypass/example/example_0965/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 30Ohm,1.8A · VLC5045T-3R3N | [B40](../../../functional_block_power_supply_inductor/example/example_0038/README.md), [B41](../../../functional_block_power_supply_inductor/example/example_0039/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/tps62133/README.md) | U2 · TPS62133RGTT | [B42](../../../functional_block_power_supply_switching_converter_tps62133/example/example_0001/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 0.75A | [B43](../../../functional_block_protection_overcurrent/example/example_0015/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TEST-POINT3 | [B44](../../../functional_block_test_contact/example/example_0551/README.md), [B45](../../../functional_block_test_contact/example/example_0552/README.md), [B46](../../../functional_block_test_contact/example/example_0553/README.md) |
<!-- pattern-examples:end -->
