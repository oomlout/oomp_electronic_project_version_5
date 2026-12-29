<!-- pattern-examples:start -->
# Motor Shield v1.1 · example_0008

[board_pattern_drive_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11)

[<img src="../../../oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2f7a11 modules">](../../../oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/README.md#inside-the-board)

Source · adafruit · 2f7a11 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | LED1 · LED3MM | [B1](../../../functional_block_indicator_activity/example/example_0066/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/l293/README.md) | 2 × L293E | [B2](../../../functional_block_drive_motor_l293/example/example_0003/README.md), [B3](../../../functional_block_drive_motor_l293/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 8 × 0.1uF · 2 × 100uF/16V | [B4](../../../functional_block_analog_capacitor/example/example_0076/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0081/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0082/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0083/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0084/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0085/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0077/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0078/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0079/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0080/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10k | [B14](../../../functional_block_analog_rail_bias/example/example_0136/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | RN1 · RNX9 | [B15](../../../functional_block_configuration_resistor_network/example/example_0064/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | PWR0 · JP1E | [B16](../../../functional_block_configuration_strap/example/example_0062/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | 2 × TERM5 | [B17](../../../functional_block_connector_contact/example/example_0016/README.md), [B18](../../../functional_block_connector_contact/example/example_0017/README.md) |
| [Host breakout header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | JP3 · 1 pads | [B19](../../../functional_block_connector_header/example/example_0247/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 2 × 3 pads · 2.54 mm · 6 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_0248/README.md), [B21](../../../functional_block_connector_header/example/example_0249/README.md), [B23](../../../functional_block_connector_header/example/example_0251/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 6 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_0250/README.md), [B27](../../../functional_block_connector_header/example/example_0255/README.md) |
| [Host breakout header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 2 × 6 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_0252/README.md), [B26](../../../functional_block_connector_header/example/example_0254/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | JP10 · 6 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_0253/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_0256/README.md), [B29](../../../functional_block_connector_header/example/example_0257/README.md) |
| [Power](../../../../navigation/functional_block/connector/power/README.md) | EXT_PWR0 · PINHEAD | [B30](../../../functional_block_connector_power/example/example_0005/README.md) |
| [Shift register](../../../../navigation/functional_block/logic/shift_register/74hc595/README.md) | IC3 · 74HCT595N | [B31](../../../functional_block_logic_shift_register_74hc595/example/example_0002/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 100uF/6V · 2 × 0.1uF + 1 more | [B32](../../../functional_block_power_supply_bypass/example/example_0248/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0249/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0250/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0251/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0252/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0253/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | RESET0 · Reset | [B38](../../../functional_block_programming_reset/example/example_0017/README.md) |
<!-- pattern-examples:end -->
