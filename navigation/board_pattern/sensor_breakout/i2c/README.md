<!-- board-pattern:start -->
# I²C sensor breakout

[board_pattern](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern)\_[sensor_breakout](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern/sensor_breakout)\_[i2c](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern/sensor_breakout/i2c)

Exposes the sensor over SDA and SCL. Check pull-ups, supply levels and address selection against the schematic.

[Up one level](../README.md) · [Part record](../../../../parts/board_pattern_sensor_breakout_i2c/README.md)

[SparkFun I²C sensor breakout](sparkfun/README.md) · [Adafruit I²C sensor breakout](adafruit/README.md)

**Required** · [sensor](../../../../parts/functional_block_sensor/README.md) · [connector](../../../../parts/functional_block_connector/README.md)

**Optional** · [power supply](../../../../parts/functional_block_power_supply/README.md) · [level translation](../../../../parts/functional_block_level_translation/README.md) · [indicator](../../../../parts/functional_block_indicator/README.md) · [connector i2c](../../../../parts/functional_block_connector_i2c/README.md)

## Examples

### [SparkFun BME680](../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/README.md)

U1 shares clock and data with J5 and J7. J2 exposes chip select. Check the pull-up jumpers before chaining boards.

[<img src="../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun BME680 dimensional drawing">](../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/functional_blocks.pdf)

### [SparkFun BMP384](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/README.md)

Both Qwiic sockets share the bus. J3 exposes interrupt, address and chip select.

[<img src="../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun BMP384 dimensional drawing">](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/presentation/functional_blocks.pdf)

### [SparkFun Micro BMP384](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/README.md)

A single Qwiic socket carries the bus. Chip select is tied to VDD and J2 exposes the interrupt.

[<img src="../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun Micro BMP384 dimensional drawing">](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/presentation/functional_blocks.pdf)

### [SparkFun Qwiic BME280](../../../../parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/README.md)

U1 shares both bus lines with J1 and J2. The same signals also reach J3.

[<img src="../../../../parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun Qwiic BME280 dimensional drawing">](../../../../parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../../../../parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../../../../parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/presentation/functional_blocks.pdf)

### [Adafruit BME680](../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/README.md)

U2 regulates the sensor rail. Q2 connects the two QT sockets to the sensor bus on the 3.3 V side.

[<img src="../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="Adafruit BME680 dimensional drawing">](../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/functional_blocks.pdf)

### [Adafruit ADXL345 STEMMA QT](../../../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md)

Both QT sockets connect through Q2. The board name says ADXL345 while the schematic and BOM identify U1 as ADXL343. Verify the fitted device.

[<img src="../../../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="Adafruit ADXL345 STEMMA QT dimensional drawing">](../../../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../../../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../../../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/functional_blocks.pdf)
<!-- board-pattern:end -->
