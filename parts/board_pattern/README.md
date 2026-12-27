<!-- board-pattern:start -->
# Board patterns

<!-- square:start -->
[Browse by function](../../docs/functional_blocks/README.md) · [board_pattern](../../navigation/board_pattern/README.md)

[<img width="360" src="../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/presentation/module_square.svg" alt="5fe10d modules">](../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#inside-the-board)

[Adafruit CH552 QT Py · 5fe10d](../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#inside-the-board) · [Open square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d)

[Spark Funws2812b Breakout · 9cb623](../oomp_project_github_sparkfun_ws2812_breakout_spark_funws2812b_breakout_current/README.md#inside-the-board) · [Adafruit Neo Pixel Ring 12 · 178a0c](../oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_12_current/README.md#inside-the-board)
<!-- square:end -->



[board_pattern](https://github.com/oomlout/oomp_electronic_project_version_5/tree/main/navigation/board_pattern)

Reusable arrangements of functional blocks for a complete board.

[Navigation](../../navigation/board_pattern/README.md) · [YAML](working.yaml) · [AI notes](README_AI.md)

[MCU breakout](../../navigation/board_pattern/mcu_breakout/README.md) · [Sensor breakout](../../navigation/board_pattern/sensor_breakout/README.md)

## Examples

### [SparkFun Arduino Pro Mini 328](../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/README.md)

U1 is marked ATMEGA328. JP6 exposes A0 to A3 and JP7 exposes D2 to D9.

[<img src="../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun Arduino Pro Mini 328 dimensional drawing">](../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · Source example only

### [SparkFun BME680](../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/README.md)

U1 shares clock and data with J5 and J7. J2 exposes chip select. Check the pull-up jumpers before chaining boards.

[<img src="../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun BME680 dimensional drawing">](../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/functional_blocks.pdf)

### [SparkFun BMP384](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/README.md)

Both Qwiic sockets share the bus. J3 exposes interrupt, address and chip select.

[<img src="../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun BMP384 dimensional drawing">](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/presentation/functional_blocks.pdf)

### [SparkFun Micro BMP384](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/README.md)

A single Qwiic socket carries the bus. Chip select is tied to VDD and J2 exposes the interrupt.

[<img src="../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun Micro BMP384 dimensional drawing">](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/oomp_normalized/presentation/functional_blocks.pdf)

### [SparkFun Qwiic BME280](../oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/README.md)

U1 shares both bus lines with J1 and J2. The same signals also reach J3.

[<img src="../oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="SparkFun Qwiic BME280 dimensional drawing">](../oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/oomp_normalized/presentation/functional_blocks.pdf)

### [Adafruit BME680](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/README.md)

U2 regulates the sensor rail. Q2 connects the two QT sockets to the sensor bus on the 3.3 V side.

[<img src="../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="Adafruit BME680 dimensional drawing">](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/functional_blocks.pdf)

### [Adafruit ADXL345 STEMMA QT](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md)

Both QT sockets connect through Q2. The board name says ADXL345 while the schematic and BOM identify U1 as ADXL343. Verify the fitted device.

[<img src="../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.png" width="400" alt="Adafruit ADXL345 STEMMA QT dimensional drawing">](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.png)

[Schematic](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) · [Block diagram](../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/functional_blocks.pdf)
<!-- board-pattern:end -->
