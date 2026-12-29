<!-- pattern-examples:start -->
# Adafruit OV5640 Breakout · example_0001

[board_pattern_interface_camera](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab)

[<img src="../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5b44ab modules">](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/README.md#inside-the-board)

Source · adafruit · 5b44ab · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Oscillator](../../../../navigation/functional_block/clock/oscillator/README.md) | OSC1 · 24MHz 3.3V Oscillator | [B1](../../../functional_block_clock_oscillator/example/example_0001/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 10K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/tlv743/README.md) | U1 · TLV74315<br>Input bypass C11 · Output bypass C10 · Output bypass C13 · Output bypass C7 · Output bypass C8 | [B3](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/tlv743/README.md) | U2 · TLV74328<br>Input bypass C2 · Output bypass C3 · Output bypass C5 · Output bypass C9 | [B4](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 22pF | [B5](../../../functional_block_analog_capacitor/example/example_0180/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0181/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0264/README.md) |
| [Clock select](../../../../navigation/functional_block/configuration/clock_select/README.md) | SJ1 · SOLDERJUMPER_2WAY | [B8](../../../functional_block_configuration_clock_select/example/example_0001/README.md) |
| [Pulldown](../../../../navigation/functional_block/configuration/pulldown/README.md) | R6 · 10K | [B9](../../../functional_block_configuration_pulldown/example/example_0005/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ2 · SOLDERJUMPER | [B10](../../../functional_block_configuration_address/example/example_0034/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ3 · SOLDERJUMPERCLOSED | [B11](../../../functional_block_configuration_strap/example/example_0141/README.md) |
| [Camera](../../../../navigation/functional_block/connector/camera/README.md) | X1 · CAMERA_OV2640 | [B12](../../../functional_block_connector_camera/example/example_0001/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 9 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0469/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/dual_row/README.md) | JP2 · 2 × 9 · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0470/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B15](../../../functional_block_indicator_status/example/example_0137/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 10uF | [B16](../../../functional_block_power_supply_bypass/example/example_0408/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · ferrite | [B17](../../../functional_block_power_supply_ferrite/example/example_0030/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 10K | [B18](../../../functional_block_programming_reset_bias/example/example_0028/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MM | [B19](../../../functional_block_test_contact/example/example_0163/README.md) |
<!-- pattern-examples:end -->
