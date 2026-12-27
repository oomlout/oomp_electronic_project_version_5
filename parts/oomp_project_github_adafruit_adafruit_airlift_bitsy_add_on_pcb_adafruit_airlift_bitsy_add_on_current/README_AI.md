<!-- oomp:reference:start -->
# Adafruit Airlift Bitsy Add On

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_airlift_bitsy_add_on_pcb_adafruit_airlift_bitsy_add_on_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_airlift_bitsy_add_on_pcb_adafruit_airlift_bitsy_add_on_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `177aa78d9718010f13550fbc7d3151cf66f085f0c0eb7bd11f2d587a6558fea7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_spi_adafruit` · proposed · machine · 126 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_airlift_bitsy_add_on_pcb_adafruit_airlift_bitsy_add_on_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Module controls | SCL/SDA reach IC4. ESP_CS controls IC3. Check SJ6–8 for ETX, ERX and GPIO0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Radio SPI | MOSI and SCK reach U5. MISO returns via IC3 alongside host GPIO. |
<!-- catalogue-blocks:end -->
