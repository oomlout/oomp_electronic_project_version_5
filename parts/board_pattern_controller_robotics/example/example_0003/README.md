<!-- pattern-examples:start -->
# Adafruit Crickit HAT · example_0003

[board_pattern_controller_robotics](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fda2a)

[<img src="../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5fda2a modules">](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/README.md#inside-the-board)

Source · adafruit · 5fda2a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | TP29 · SEWTAPPCB_ALLIGATOR | [B1](../../../functional_block_connector_sew_tab/example/example_0015/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | POWEROK0 · green | [B2](../../../functional_block_indicator_status_power/example/example_0026/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | red · yellow | [B3](../../../functional_block_indicator_activity/example/example_0076/README.md), [B4](../../../functional_block_indicator_activity/example/example_0077/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21g/README.md) | IC1 · ATSAMD21G<br>Local bypass C19 (inferred) | [B5](../../../functional_block_controller_microcontroller_atsamd21g/example/example_0001/README.md), [B55](../../../functional_block_power_supply_bypass/example/example_0243/README.md) |
| [Darlington array](../../../../navigation/functional_block/drive/darlington_array/README.md) | IC2 · ULN2003AD | [B6](../../../functional_block_drive_darlington_array/example/example_0002/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/drv8833/README.md) | U2 · DRV8833PWPR | [B7](../../../functional_block_drive_motor_drv8833/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U1 · mic5225-3.3<br>Output bypass C17 | [B8](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0022/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 10uF + 3 more | [B9](../../../functional_block_analog_capacitor/example/example_0185/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0186/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0534/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0409/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0475/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0101/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1N4148 · 2 × MBA120 | [B15](../../../functional_block_analog_diode/example/example_0230/README.md), [B16](../../../functional_block_analog_diode/example/example_0231/README.md), [B17](../../../functional_block_analog_diode/example/example_0107/README.md), [B18](../../../functional_block_analog_diode/example/example_0108/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 264K · 2 × 0.2Ω + 5 more | [B19](../../../functional_block_analog_rail_bias/example/example_0496/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0497/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0277/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0171/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_0499/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_0500/README.md), [B25](../../../functional_block_analog_rail_bias/example/example_0173/README.md), [B26](../../../functional_block_analog_rail_bias/example/example_0174/README.md), [B27](../../../functional_block_analog_rail_bias/example/example_0503/README.md), [B28](../../../functional_block_analog_rail_bias/example/example_0175/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R8 · 100K | [B29](../../../functional_block_analog_resistor/example/example_0163/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q2 · AON7401 | [B30](../../../functional_block_analog_transistor/example/example_0064/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | U3 · MAX98357A<br>Local bypass C24 (inferred) | [B31](../../../functional_block_audio_amplifier/example/example_0013/README.md), [B57](../../../functional_block_power_supply_bypass/example/example_0425/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | ISENSEA · ISENSEB + 1 more | [B32](../../../functional_block_configuration_strap/example/example_0300/README.md), [B33](../../../functional_block_configuration_strap/example/example_0301/README.md), [B34](../../../functional_block_configuration_strap/example/example_0153/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/barrel/README.md) | X2 · 2.1mm DC | [B35](../../../functional_block_connector_barrel/example/example_0004/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/triple_row/README.md) | SERVO0 · 3 × 4 · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_0895/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/triple_row/README.md) | GPIO1 · 3 × 8 · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_0896/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B38](../../../functional_block_connector_header/example/example_0496/README.md), [B39](../../../functional_block_connector_header/example/example_0482/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | RPI1 · 82 pads | [B40](../../../functional_block_connector_header_raspberry_pi/example/example_0007/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 3 × 3.5mm · 5pin 3.5mm | [B41](../../../functional_block_connector_terminal/example/example_0104/README.md), [B42](../../../functional_block_connector_terminal/example/example_0105/README.md), [B43](../../../functional_block_connector_terminal/example/example_0029/README.md), [B44](../../../functional_block_connector_terminal/example/example_0107/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN1 · 4U#20329 | [B45](../../../functional_block_connector_usb/example/example_0140/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EVQQ2 · MSS-22C01G2 | [B46](../../../functional_block_input_switch/example/example_0159/README.md), [B47](../../../functional_block_input_switch/example/example_0118/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B3535 | [B48](../../../functional_block_lighting_addressable_led_ws2812/example/example_0071/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC3 · 74AHCT1G125DBV<br>Local bypass C1 (inferred) | [B49](../../../functional_block_logic_buffer/example/example_0009/README.md), [B58](../../../functional_block_power_supply_bypass/example/example_0421/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B50](../../../functional_block_power_supply_bypass/example/example_0374/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_0374/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B52](../../../functional_block_power_supply_bypass/example/example_0452/README.md), [B56](../../../functional_block_power_supply_bypass/example/example_0316/README.md) |
| [5.0V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10µF/16V + 1 more | [B53](../../../functional_block_power_supply_bypass/example/example_0244/README.md), [B59](../../../functional_block_power_supply_bypass/example/example_0625/README.md), [B60](../../../functional_block_power_supply_bypass/example/example_0627/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 10uF | [B54](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · FERRITE | [B61](../../../functional_block_power_supply_ferrite/example/example_0035/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R17 · 264K | [B62](../../../functional_block_programming_reset_bias/example/example_0015/README.md) |
| [Efuse](../../../../navigation/functional_block/protection/efuse/README.md) | IC4 · TPS259573 | [B63](../../../functional_block_protection_efuse/example/example_0001/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TPTP15R | [B64](../../../functional_block_test_contact/example/example_0403/README.md), [B65](../../../functional_block_test_contact/example/example_0259/README.md), [B66](../../../functional_block_test_contact/example/example_0294/README.md) |
<!-- pattern-examples:end -->
