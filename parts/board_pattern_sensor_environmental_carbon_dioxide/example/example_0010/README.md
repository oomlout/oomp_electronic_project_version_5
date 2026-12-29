<!-- pattern-examples:start -->
# CO2-Ampel-Pro_v12 · example_0010

[board_pattern_sensor_environmental_carbon_dioxide](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559)

[<img src="../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b15559 modules">](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md#inside-the-board)

Source · watterott · b15559 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [SAMD21 controller](../../../../navigation/functional_block/controller/microcontroller/README.md) | IC1 · ATSAMD21G18A-MU<br>Local bypass C2 · Local bypass C3 · Local bypass C4 | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| [USB and input protection](../../../../navigation/functional_block/connector/usb/type_c/README.md) | J1 · USB-C-S | [B2](../../../functional_block_connector_usb_type_c/example/example_0030/README.md) |
| [AP2111H supply](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) | IC2 · VREG-AP2111H-3V3<br>Input bypass C10 · Input bypass C9 · Output bypass C11 · Output bypass C12 | [B3](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0001/README.md) |
| [SWD and reset](../../../../navigation/functional_block/programming/debug_port/README.md) | J2 · SWD-2X5-SMD | [B4](../../../functional_block_programming_debug_port/example/example_0063/README.md) |
| [CO₂ sensor options](../../../../navigation/functional_block/sensor/environmental/carbon_dioxide/README.md) | IC3A0 · SCD30 | [B5](../../../functional_block_sensor_environmental_carbon_dioxide/example/example_0001/README.md) |
| [Qwiic port](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J4 · 4 pads · 1 mm | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0206/README.md) |
| [Pressure sensor options](../../../../navigation/functional_block/sensor/environmental/pressure/README.md) | IC7A0 · BMP280 | [B7](../../../functional_block_sensor_environmental_pressure/example/example_0001/README.md) |
| [ATECC608A](../../../../navigation/functional_block/security/authentication/README.md) | IC4 · ATECC608A-MAHDA<br>Local bypass C18 | [B8](../../../functional_block_security_authentication/example/example_0010/README.md) |
| [Light input](../../../../navigation/functional_block/sensor/optical/README.md) | T1 · PT-IN-S63DTLS | [B9](../../../functional_block_sensor_optical/example/example_0008/README.md) |
| [WINC1500 radio](../../../../navigation/functional_block/radio/wifi/README.md) | IC5 · ATWINC1500-MR210PB<br>Local bypass C23 · Local bypass C24 · Local bypass C25 | [B10](../../../functional_block_radio_wifi/example/example_0004/README.md) |
| [RFM9XW radio](../../../../navigation/functional_block/radio/lora/README.md) | IC6 · RFM9XW<br>Local bypass C26 · Local bypass C27 | [B11](../../../functional_block_radio_lora/example/example_0001/README.md) |
| [Four WS2812B pixels](../../../../navigation/functional_block/lighting/addressable_led/README.md) | D3 · BAS3010 | [B12](../../../functional_block_lighting_addressable_led/example/example_0007/README.md) |
| [Sounder and driver](../../../../navigation/functional_block/audio/buzzer/README.md) | T2 · N-Chn | [B13](../../../functional_block_audio_buzzer/example/example_0026/README.md) |
| [Status and input](../../../../navigation/functional_block/indicator/status/README.md) | D2 · red | [B14](../../../functional_block_indicator_status/example/example_0443/README.md) |
<!-- pattern-examples:end -->
