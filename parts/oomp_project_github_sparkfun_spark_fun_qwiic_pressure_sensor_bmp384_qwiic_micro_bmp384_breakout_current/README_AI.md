<!-- oomp:reference:start -->
# BMP384 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `262b85fb5aae4d7eb66a5ec6b36afad9d668f891c17d7c7fcc635e5e4a103f83`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->

<!-- oomp:blocks:start -->
## Functional block evidence

[Terminal assignments and whole-net routing](oomp_normalized/analysis/functional_blocks.yaml) · [Harvest notes](../../report/functional_blocks/harvest/wave_a/fc6419/notes.yaml)

Use the schematic-to-PCB mapping in routing.routes. Track lengths omit zone fills and via barrels. Inspect jumpers on hardware.

- B1 [functional_block_connector_i2c_qwiic_sparkfun_qwiic_spar_19833](../functional_block_connector_i2c_qwiic_sparkfun_qwiic_spar_19833/README.md) · layout_001
- B2 [functional_block_sensor_environmental_bmp384_sparkfun_qwiic_spar_19833](../functional_block_sensor_environmental_bmp384_sparkfun_qwiic_spar_19833/README.md) · layout_001
- B3 [functional_block_communication_handshake_cs_address_sparkfun_qwiic_spar_19662](../functional_block_communication_handshake_cs_address_sparkfun_qwiic_spar_19662/README.md) · layout_002
- B4 [functional_block_communication_i2c_pullups_sparkfun_qwiic_spar_19662](../functional_block_communication_i2c_pullups_sparkfun_qwiic_spar_19662/README.md) · layout_002
- B5 [functional_block_indicator_status_power_sparkfun_qwiic_spar_19662](../functional_block_indicator_status_power_sparkfun_qwiic_spar_19662/README.md) · layout_002
- B6 [functional_block_connector_header_auxiliary_sparkfun_qwiic_spar_19833](../functional_block_connector_header_auxiliary_sparkfun_qwiic_spar_19833/README.md) · layout_001
<!-- oomp:blocks:end -->
