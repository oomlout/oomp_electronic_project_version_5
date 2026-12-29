<!-- pattern-examples:start -->
# Metro M4 Express Air Lift · example_0032

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c2218f)

[<img src="../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c2218f modules">](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/README.md#inside-the-board)

Source · adafruit · c2218f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 100K · 1K + 1 more | [B1](../../../functional_block_configuration_resistor_network/example/example_0251/README.md), [B2](../../../functional_block_configuration_resistor_network/example/example_0125/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0252/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd51j19/README.md) | U$1 · ATSAMD51J19 | [B4](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0005/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | X6 · ESP32_WROOM32 | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0027/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · NCP1117ST50T3G<br>Output bypass C2 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0023/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Output bypass C3 · Output bypass C6 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0056/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × .1u · 2 × 22pF + 3 more | [B8](../../../functional_block_analog_capacitor/example/example_0221/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0225/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0226/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0227/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0222/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0444/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0445/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR120 | [B15](../../../functional_block_analog_diode/example/example_0128/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10K · 1K | [B16](../../../functional_block_analog_rail_bias/example/example_0313/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0314/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 10K · 330R | [B18](../../../functional_block_analog_resistor/example/example_0180/README.md), [B19](../../../functional_block_analog_resistor/example/example_0293/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | X4 · 32.768 | [B20](../../../functional_block_clock_crystal/example/example_0051/README.md) |
| [Ground link](../../../../navigation/functional_block/configuration/ground_link/README.md) | GROUND1 · SOLDERJUMPERCLOSED | [B21](../../../functional_block_configuration_ground_link/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · AREF_3V | [B22](../../../functional_block_configuration_strap/example/example_0160/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 8 pads · 2.54 mm + 1 more | [B23](../../../functional_block_connector_header/example/example_1044/README.md), [B24](../../../functional_block_connector_header/example/example_1045/README.md), [B26](../../../functional_block_connector_header/example/example_1047/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | POWER0 · 8 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_1046/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X2 · 2 × 5 · 1.27 mm | [B27](../../../functional_block_connector_header/example/example_0545/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | ICSP0 · 2 × 3 · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_1049/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | JP1 · 1 pads | [B29](../../../functional_block_connector_header/example/example_0546/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | X5 · 2.1mm | [B30](../../../functional_block_connector_power_barrel/example/example_0007/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · 20329 | [B31](../../../functional_block_connector_usb/example/example_0141/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | 2 × YELLOW · GREEN + 2 more | [B32](../../../functional_block_indicator_status/example/example_0331/README.md), [B33](../../../functional_block_indicator_status/example/example_0332/README.md), [B34](../../../functional_block_indicator_status/example/example_0104/README.md), [B35](../../../functional_block_indicator_status/example/example_0334/README.md), [B36](../../../functional_block_indicator_status/example/example_0335/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EVQQ 6mm · SWITCH_SPDT | [B37](../../../functional_block_input_switch/example/example_0332/README.md), [B38](../../../functional_block_input_switch/example/example_0181/README.md) |
| [74lvc1](../../../../navigation/functional_block/level_translation/integrated/74lvc1/README.md) | IC3 · 74LVC1G125D | [B39](../../../functional_block_level_translation_integrated_74lvc1/example/example_0002/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC1 · 74AHC1G125 | [B40](../../../functional_block_logic_buffer/example/example_0024/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · GD25Q16<br>Local bypass C16 (inferred) | [B41](../../../functional_block_memory_flash/example/example_0027/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0451/README.md) |
| [Bulk](../../../../navigation/functional_block/power_supply/bulk/README.md) | 47uF+/6.3V+ · 47uF/25V | [B42](../../../functional_block_power_supply_bulk/example/example_0005/README.md), [B43](../../../functional_block_power_supply_bulk/example/example_0006/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × .1u · 3 × 10uF + 1 more | [B44](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B50](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B52](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B53](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 0.1uF | [B49](../../../functional_block_power_supply_bypass/example/example_0452/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB2 · FERRITE | [B54](../../../functional_block_power_supply_ferrite/example/example_0040/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 10uH | [B55](../../../functional_block_power_supply_inductor/example/example_0020/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | 2 × DMP3098L-7 | [B56](../../../functional_block_power_supply_input_switch/example/example_0010/README.md), [B57](../../../functional_block_power_supply_input_switch/example/example_0017/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F2 · FUSE | [B58](../../../functional_block_programming_reset/example/example_0076/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R15 · 10K | [B59](../../../functional_block_programming_reset_bias/example/example_0062/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/README.md) | ECC1 · ATECC108 | [B60](../../../functional_block_security_authentication/example/example_0004/README.md) |
<!-- pattern-examples:end -->
