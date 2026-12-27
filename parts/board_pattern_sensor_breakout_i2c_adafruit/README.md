<!-- board-pattern:start -->
# Adafruit I²C sensor breakout

[board_pattern](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern)\_[sensor_breakout](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern/sensor_breakout)\_[i2c](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern/sensor_breakout/i2c)\_[adafruit](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern/sensor_breakout/i2c/adafruit)

Compare Adafruit designs for bus access, including STEMMA QT connectors where fitted.

[Navigation](../../navigation/board_pattern/sensor_breakout/i2c/adafruit/README.md) · [YAML](working.yaml) · [AI notes](README_AI.md)

**Required** · [sensor](../functional_block_sensor/README.md) · [connector](../functional_block_connector/README.md)

**Optional** · [power supply](../functional_block_power_supply/README.md) · [level translation](../functional_block_level_translation/README.md) · [indicator](../functional_block_indicator/README.md) · [connector i2c](../functional_block_connector_i2c/README.md)

## Examples

### [Adafruit BME680](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/README.md)

U2 regulates the sensor rail. Q2 connects the two QT sockets to the sensor bus on the 3.3 V side.

[<img src="../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="Adafruit BME680 dimensional drawing">](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/functional_blocks.pdf)

### [Adafruit ADXL345 STEMMA QT](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md)

Both QT sockets connect through Q2. The board name says ADXL345 while the schematic and BOM identify U1 as ADXL343. Verify the fitted device.

[<img src="../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="Adafruit ADXL345 STEMMA QT dimensional drawing">](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/functional_blocks.pdf)
<!-- board-pattern:end -->
