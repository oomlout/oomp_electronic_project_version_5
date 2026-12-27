<!-- oomp:reference:start -->
# Adafruit BME680

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e3b9dcf14a7bf447248275dcd9f9d625d83a41926038486c45d036738f5cfc3e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->

<!-- oomp:blocks:start -->
## Functional block evidence

[Terminal assignments and whole-net routing](oomp_normalized/analysis/functional_blocks.yaml) · [Harvest notes](../../report/functional_blocks/harvest/wave_a/d42e21/notes.yaml)

Use the schematic-to-PCB mapping in routing.routes. Track lengths omit zone fills and via barrels. Inspect jumpers on hardware.

- B1 [functional_block_connector_i2c_stemma_qt_adafruit_stemma_qt_adaf_bme680](../functional_block_connector_i2c_stemma_qt_adafruit_stemma_qt_adaf_bme680/README.md) · layout_001
- B2 [functional_block_level_translation_mosfet_dual_i2c_adafruit_stemma_qt_adaf_1231](../functional_block_level_translation_mosfet_dual_i2c_adafruit_stemma_qt_adaf_1231/README.md) · layout_002
- B3 [functional_block_sensor_environmental_bme680_adafruit_stemma_qt_adaf_bme680](../functional_block_sensor_environmental_bme680_adafruit_stemma_qt_adaf_bme680/README.md) · layout_001
- B4 [functional_block_power_supply_linear_regulator_3_3_volt_ap2112k_adafruit_stemma_qt_adaf_1231](../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k_adafruit_stemma_qt_adaf_1231/README.md) · layout_002
- B5 [functional_block_indicator_status_power_adafruit_stemma_qt_adaf_bme680](../functional_block_indicator_status_power_adafruit_stemma_qt_adaf_bme680/README.md) · layout_001
- B6 [functional_block_communication_handshake_cs_address_adafruit_stemma_qt_adaf_bme680](../functional_block_communication_handshake_cs_address_adafruit_stemma_qt_adaf_bme680/README.md) · layout_001
<!-- oomp:blocks:end -->
