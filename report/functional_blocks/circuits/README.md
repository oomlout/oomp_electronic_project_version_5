# From a board to one circuit

Read each row from left to right. The project shows the modules on one PCB. The pattern compares boards that share a purpose. The function shows the pins and support parts for one implementation. Select any image to open the full drawing.

| Project | Pattern | Function |
|---|---|---|
| [![Adafruit BME680 modules](d42e21.png)](d42e21.svg) | [![Multi-parameter sensor frequencies](d42e21_pattern.png)](d42e21_pattern.svg) | [![AP2112K regulator pins and bypass](d42e21_function.png)](d42e21_function.svg) |
| [BME680 board](../../../parts/board_pattern_sensor_environmental_multi_parameter/example/example_0013/README.md) | [Multi-parameter environment](../../../parts/board_pattern_sensor_environmental_multi_parameter/README.md) | [AP2112K example](../../../parts/functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |
| [![SparkFun magnetic tile modules](6e8748.png)](6e8748.svg) | [![Magnetic sensor array](6e8748_pattern.png)](6e8748_pattern.svg) | [![Serial ADC pins and inferred bypass](6e8748_function.png)](6e8748_function.svg) |
| [Magnetic tile](../../../parts/board_pattern_sensor_magnetic_imaging/example/example_0001/README.md) | [Magnetic sensor array](../../../parts/board_pattern_sensor_magnetic_imaging/README.md) | [ADC example](../../../parts/functional_block_analog_adc/example/example_0001/README.md) |

## What to look for

**BME680** · U2 regulates the supply. C2 connects VCC to ground at the input and C3 connects 3.3 V to ground at the output. Compare the [SparkFun implementation](../../../parts/board_pattern_sensor_environmental_multi_parameter/example/example_0008/README.md). Frequencies describe observed groups. They do not define which modules a board must contain.

**Magnetic tile** · The [previous drawing](before.png) grouped eleven capacitors as a power supply. The header brings in 3.3 V. C1–C8 remain shared rail bypass. Placement suggests C9 serves U106, C10 serves U104 and C11 serves U105. The ADC value says AD7680 and the symbol says AD7940, so the exact device remains unresolved.

## Connector examples

[Arduino shield](c0e8d2.svg) · [1.27 mm SWD](../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) · [2.54 mm GPIO](../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) · [JST](../../../navigation/functional_block/connector/jst/README.md) · [Power and data](../../../navigation/functional_block/connector/power_and_data/README.md)

[All six graphics](review.png) · [Classification guide](../../../boards/functional_blocks/connectors/README.md) · [How capacitor assignments are made](../../../boards/functional_blocks/circuits/README.md)
